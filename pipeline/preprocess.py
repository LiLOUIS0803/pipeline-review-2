"""Shared pre-processing used by more than one stage of the pipeline."""

# Pixels of context kept around each box, so objects touching the box edge are not cut off.
MARGIN = 4


def pixel(image, x, y):
    """Brightness (0-255) of one pixel: the blob covering (x, y), else the background."""
    for blob in image["blobs"]:
        if blob["x"] <= x < blob["x"] + blob["w"] and blob["y"] <= y < blob["y"] + blob["h"]:
            return blob["value"]
    return image["background"]


def crop_regions(image, boxes):
    """Cut each box out of the image.

    Returns a list of crops (each crop is a 2D list of pixel values, rows first),
    one crop per box, in the same order as `boxes`.
    """
    crops = []
    for x1, y1, x2, y2 in boxes:
        crop = [[pixel(image, x, y) for x in range(x1 - MARGIN, x2 + MARGIN)]
                for y in range(y1 - MARGIN, y2 + MARGIN)]
        crops.append(crop)
    return crops
