"""Render an illustrated Oria workflow and its social cover from local fixtures."""

import argparse
import json
from functools import lru_cache
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont


SIZE = (1280, 640)
STAGE = (488, 116, 1216, 526)
PAPER = '#fcfdff'
WHITE = '#f6f7ff'
INK = '#131d43'
MUTED = '#506080'
LIGHT = '#c4ccef'
LINE = '#dce3f4'
BLUE = '#3157e7'
IRIS = '#a1b2ff'
FRAME_COUNT = 44
FONT_DIRS = (Path.home() / 'Library/Fonts', Path('/Library/Fonts'))


@lru_cache(maxsize=32)
def font(size, weight='Regular', display=False):
    family = 'InterDisplay' if display else 'Inter'
    for folder in FONT_DIRS:
        path = folder / f'{family}-{weight}.otf'
        if path.is_file():
            return ImageFont.truetype(str(path), size)
    fallback = 'DejaVuSans.ttf' if weight == 'Regular' else 'DejaVuSans-Bold.ttf'
    try:
        return ImageFont.truetype(fallback, size)
    except OSError:
        return ImageFont.load_default(size=size)


def text(draw, x, y, value, size, color=INK, weight='Regular', anchor='lt', display=False):
    draw.text((x, y), value, font=font(size, weight, display), fill=color, anchor=anchor)


def lines(draw, value, face, width):
    result = []
    line = ''
    for word in value.split():
        trial = f'{line} {word}'.strip()
        if line and draw.textlength(trial, font=face) > width:
            result.append(line)
            line = word
        else:
            line = trial
    if line:
        result.append(line)
    return result


def copy(draw, x, y, value, width, size, color=INK, weight='Regular', max_lines=1,
         display=False):
    for point_size in range(size, size - 5, -1):
        face = font(point_size, weight, display)
        wrapped = lines(draw, value, face, width)
        if len(wrapped) <= max_lines and all(draw.textlength(line, font=face) <= width for line in wrapped):
            step = round(point_size * 1.18)
            for index, line in enumerate(wrapped):
                text(draw, x, y + index * step, line, point_size, color, weight, display=display)
            return len(wrapped) * step
    raise ValueError(f'Preview text exceeds {width}px and {max_lines} line(s): {value!r}')


@lru_cache(maxsize=1)
def background():
    image = Image.new('RGB', SIZE, '#101632')
    glow = Image.new('L', SIZE)
    draw = ImageDraw.Draw(glow)
    draw.ellipse((345, -460, 1630, 845), fill=255)
    glow = glow.filter(ImageFilter.GaussianBlur(189))
    image.paste('#35468f', (0, 0, *SIZE), glow)
    shadow = Image.new('L', SIZE)
    ImageDraw.Draw(shadow).rounded_rectangle((475, 126, 1229, 548), radius=13, fill=168)
    shadow = shadow.filter(ImageFilter.GaussianBlur(24))
    image.paste('#080d25', (0, 0, *SIZE), shadow)
    path = Path(__file__).with_name('assets') / 'mark.png'
    with Image.open(path) as source:
        mark = source.convert('RGBA').resize((39, 39), Image.Resampling.LANCZOS)
    image.paste(mark, (57, 44), mark)
    draw = ImageDraw.Draw(image)
    text(draw, 105, 50, 'Oria', 26, WHITE, 'SemiBold', display=True)
    return image


def slide_header(draw, slide, *, draft=False):
    draw.rounded_rectangle(STAGE, radius=8, fill=PAPER)
    color = MUTED if draft else BLUE
    text(draw, 526, 154, slide['eyebrow'].upper(), 13, color, 'Bold')
    return copy(draw, 525, 183, slide['headline'], 650, 37, INK, 'SemiBold', 2, True)


def draft_slide(draw, story, highlight):
    slide = story['slide']
    draft = story['draft']
    header_height = slide_header(draw, {'eyebrow': slide['eyebrow'], 'headline': draft['headline']}, draft=True)
    top = 198 + header_height
    for index, row in enumerate(draft['rows']):
        y = top + index * 58
        draw.line((527, y, 1176, y), fill=LINE, width=1)
        copy(draw, 527, y + 15, row[0], 350, 24, MUTED)
        copy(draw, 908, y + 16, row[1], 265, 22, MUTED)
    if highlight and draft.get('highlight'):
        draw.rounded_rectangle((519, 470, 1184, 506), 4, fill='#fff0cd')
    copy(draw, 526, 483, draft['note'], 650, 14, MUTED)


def grid_exhibit(draw, exhibit, top):
    columns = exhibit['columns']
    rows = exhibit['rows']
    cells = exhibit['cells']
    if len(columns) != 2 or len(rows) != 2 or len(cells) != 2 or any(len(row) != 2 for row in cells):
        raise ValueError('Grid requires two axis labels and two cells per row')
    cell_top = max(255, top - 4) + 22
    cell_height = (439 - cell_top) // 2
    if cell_height < 57:
        raise ValueError('Use a shorter headline to leave room for the grid')
    left = 643
    middle = 910
    right = 1176
    fill = (('#edf0fe', '#dce4ff'), ('#f4f6fb', '#eaf0ff'))
    draw.line((left, cell_top, right, cell_top), fill=LINE)
    for column, x in enumerate((left, middle)):
        copy(draw, x + 13, cell_top - 21, columns[column], 237, 13, MUTED, 'SemiBold')
    for row, y in enumerate((cell_top, cell_top + cell_height)):
        copy(draw, 526, y + 15, rows[row], 106, 14, MUTED, 'SemiBold', 2)
        for column, x in enumerate((left, middle)):
            cell = cells[row][column]
            draw.rectangle((x, y, x + 265, y + cell_height - 1), fill=fill[row][column])
            copy(draw, x + 13, y + 12, cell['title'], 238, 17, BLUE, 'Bold')
            copy(draw, x + 13, y + 36, cell['detail'], 238, 14, MUTED, max_lines=1)


def final_slide(draw, story):
    slide = story['slide']
    header_height = slide_header(draw, slide)
    top = 217 + header_height
    exhibit = slide['exhibit']
    mode = exhibit['type']
    if mode != 'grid':
        raise ValueError(f'Unknown exhibit: {mode}')
    grid_exhibit(draw, exhibit, top)
    draw.line((526, 463, 1176, 463), fill=LINE, width=1)
    copy(draw, 526, 483, slide['note'], 642, 14, MUTED, 'SemiBold')


def shell(story, social=False):
    image = background().copy()
    draw = ImageDraw.Draw(image)
    heading = story['headline']
    if not 1 <= len(heading) <= 3:
        raise ValueError('Use one to three short lines in the display headline')
    for index, line in enumerate(heading):
        copy(draw, 57, 135 + index * 59, line, 396, 58, WHITE, 'SemiBold', display=True)
    y = 143 + len(heading) * 59
    height = copy(draw, 60, y, story['description'], 350, 21, LIGHT, max_lines=3)
    if y + height > 400:
        raise ValueError('Preview heading and description overlap the audit')
    text(draw, 1216, 55, 'Illustrative workflow · Synthetic data', 14, LIGHT, anchor='rt')
    if social:
        text(draw, 60, 570, 'Open-source Claude skills', 18, IRIS, 'SemiBold')
    return image


def progress(frame, start, duration):
    value = min(1.0, max(0.0, (frame - start) / duration))
    return 1 - (1 - value) ** 3


def comparison(story, frame):
    image = shell(story)
    draw = ImageDraw.Draw(image)
    result = story['result']
    opacity = progress(frame, 2, 12)
    start_y = round(394 + (1 - opacity) * 14)
    draw.line((60, start_y, 418, start_y), fill='#48558a')
    copy(draw, 60, start_y + 20, result['label'], 352, 15, IRIS, 'SemiBold')
    copy(draw, 58, start_y + 48, result['value'], 352, 34, WHITE, 'SemiBold', display=True)
    copy(draw, 60, start_y + 93, result['detail'], 355, 16, LIGHT, max_lines=2)
    reveal = progress(frame, 15, 17)
    if reveal < 1:
        draft_slide(draw, story, frame >= 10)
    if reveal == 1:
        final_slide(draw, story)
    elif reveal:
        redesign = image.copy()
        final_slide(ImageDraw.Draw(redesign), story)
        left, top, right, bottom = STAGE
        edge = left + round((right - left) * reveal)
        portion = (left, top, edge, bottom + 1)
        image.paste(redesign.crop(portion), portion[:2])
        draw.line((edge, top + 8, edge, bottom - 8), fill=IRIS, width=2)
    label = story['slide'].get('label', 'Illustrative slide with Oria')
    text(draw, 488, 86, label if reveal >= .6 else story['draft']['label'],
         15, WHITE, 'SemiBold')
    draw.line((60, 565, 1216, 565), fill='#556399')
    flow = story['flow']
    if len(flow) != 3:
        raise ValueError('The workflow footer needs exactly three steps')
    for index, x in enumerate((60, 437, 805)):
        active = (frame < 10 and index == 0) or (10 <= frame < 23 and index == 1) or (frame >= 23 and index == 2)
        if active:
            draw.line((x, 565, x + 49, 565), fill=IRIS, width=3)
        copy(draw, x, 585, flow[index], 341, 16, WHITE if active else LIGHT, 'SemiBold' if active else 'Regular')
    return image


def social(story, output):
    image = shell(story, social=True)
    final_slide(ImageDraw.Draw(image), story)
    draw = ImageDraw.Draw(image)
    text(draw, 488, 86, story['slide'].get('label', 'Illustrative slide with Oria'), 15, WHITE, 'SemiBold')
    output.parent.mkdir(parents=True, exist_ok=True)
    image.save(output)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--scenes', type=Path, required=True)
    parser.add_argument('--id', default='skill-comparison', choices=['skill-comparison'])
    output = parser.add_mutually_exclusive_group(required=True)
    output.add_argument('--out', type=Path)
    output.add_argument('--social', type=Path)
    parser.add_argument('--jobs', type=int, default=1, help=argparse.SUPPRESS)
    args = parser.parse_args()
    scene = json.loads((args.scenes / f'{args.id}.json').read_text(encoding='utf-8-sig'))
    story = scene['story']
    if args.social:
        social(story, args.social)
    else:
        args.out.mkdir(parents=True, exist_ok=True)
        frames = [comparison(story, index) for index in range(FRAME_COUNT)]
        swatches = Image.new('RGB', (SIZE[0], SIZE[1] * 2))
        swatches.paste(frames[10], (0, 0))
        swatches.paste(frames[-1], (0, SIZE[1]))
        palette = swatches.quantize(colors=256, method=Image.Quantize.MEDIANCUT)
        frames = [frame.quantize(palette=palette, dither=Image.Dither.FLOYDSTEINBERG) for frame in frames]
        frames[0].save(args.out / f'{args.id}.gif', save_all=True, append_images=frames[1:],
                       duration=[110] * (len(frames) - 1) + [1700], loop=0, disposal=1)


if __name__ == '__main__':
    main()
