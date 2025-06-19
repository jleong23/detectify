"""
image_search.py

A command line interface for managing and searching images based on detected objects.
"""
import os
import click
from image_search_manager import ImageSearchManager
from json_index_storage import JSONIndexStorage


# Create a global instance of ImageSearchManager to manage image search operations
storage = JSONIndexStorage()
manager = ImageSearchManager(storage)
IMAGE_DIRECTORY = "example_images"


@click.group()
def main():
    """
    Command line interface for image search operations."""

#
# Each of the functions below is the entry point of a use case for the command line application.
# Call your code from each of these functions, but do not include all of your code in the functions
# in this file.
#


@main.command()
@click.argument('image_path', type=click.Path(exists=True, dir_okay=False))
def add(image_path: str) -> None:
    """
    Add an image to the database by detecting its objects and storing them.

    :param image_path: Path to the image file.
    """
    manager.add_image(image_path)
    labels = manager.get_labels(image_path)
    print(f"Detected objects: {', '.join(sorted(labels))}")


def index_images(IMAGE_DIRECTORY: str) -> None:
    """
    Index all images in the specified directory or a single image file if they have not been indexed yet.
    :param image_path: Path to the directory or a single image file.
    """
    if not os.path.exists(IMAGE_DIRECTORY):
        print(f"Path does not exist: {IMAGE_DIRECTORY}")
        return

    database = manager.get_database()
    for filename in os.listdir(IMAGE_DIRECTORY):
        path = os.path.join(IMAGE_DIRECTORY, filename)
        if filename.lower().endswith(('.jpg', '.jpeg')):
            if path not in database:
                manager.add_image(path)


@main.command()
@click.option('--all/--some', default=True, show_default=True,
              help='List images that match all/some query terms')
@click.argument('terms', nargs=-1, required=True)
def search(all: bool, terms) -> None:
    """
    Search for images matching the given object labels

    :param all: If True, return images that match all terms.
                If False, return images that match any term.
    :param terms: Object labels to search for.
    """
    index_images(IMAGE_DIRECTORY)
    matched_images = sorted(manager.search(terms, match_all=all))

    # Print the results
    for img in matched_images:
        labels = manager.get_labels(img)
        print(f"- {img}: {', '.join(sorted(labels))}")
    print(f"{len(matched_images)} matches found.")


@main.command()
@click.option('--k', default=1, type=click.IntRange(1), show_default=True,
              help='Number of matches to return')
@click.argument('image_path', type=click.Path(exists=True, dir_okay=False))
def similar(k, image_path):
    """
    Find and display the k most similar images to the given input image.

    :param k: Number of similar images to return.
    :param image_path: Path to the input image file.
    """

    index_images(IMAGE_DIRECTORY)

    # Get top k similar images with scores
    image_scores = manager.find_similar(image_path, k=k, return_scores=True)

    for path, score in image_scores:
        print(f"{score:.4f} {path}")


@main.command()
def list():
    """ 
    List all indexed images in the database with their associated labels.
    """
    database = manager.get_database()
    for path, labels in sorted(database.items()):

        print(f"{path}: {', '.join(sorted(labels))}")


# Entry point for running the CLI
if __name__ == '__main__':
    main()
