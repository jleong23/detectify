"""
image_search_manager.py 

ImageSearchManager class for managing image search operations.
"""
from matching_engine import find_similar_images
from object_detector import detect_objects, ALL_LABELS
from index_access import IndexAccess
from similarity_calculation import CosineSimilarity
from index_storage import IndexStorage


class ImageSearchManager:
    """
    Class for managing image search operations including adding images,
    finding similar images, searching by labels, and retrieving labels.
    """

    def __init__(self, storage: IndexStorage):
        """
        Initialise ImageSearchManager with storage.
        """
        self.index = IndexAccess(storage)

    def add_image(self, image_path: str) -> None:
        """
        Detects objects in the image and adds it to the index.
        :param image_path: Path to the image file to be added.
        """
        labels = self.get_image_labels(image_path)

        self.index.add_image(image_path, labels)

    def find_similar(self, image_path: str, k: int = 1, return_scores=False):
        """
        Find similar images based on the labels detected in the input image.

        :param image_path: Path to the input image.
        :param k: Number of similar images to return.
        :param return_scores: If True, return scores along with image paths.
        :return: List of similar image paths and scores if return_scores is True. 
                 Else, returns only paths.
        """
        database = self.index.get_all_images()  # Get stored images and their labels from index
        # Detect labels in the input image
        image_labels = self.get_image_labels(image_path)

        calculation = CosineSimilarity(ALL_LABELS)

        print(f"Labels for input image: {image_labels}")
        # Find k most similar images based on labels
        results = find_similar_images(
            set(image_labels), database, k, calculation, exclude_path=image_path)

        if return_scores:
            return results

        return [path for path, _ in results]

    def image_matches_all_terms(self, labels: set[str], query_terms: list[str]) -> bool:
        """
        Check if all query terms are present in the image labels.

        :param labels: Set of labels associated with the image.
        :param query_terms: List of query terms to match against.
        :return: True if all terms match, False otherwise.
        """
        return all(term in labels for term in query_terms)

    def image_matches_any_term(self, labels: set[str], query_terms: list[str]) -> bool:
        """
        Check if any query term is present in the image labels.

        :param labels: Set of labels associated with the image.
        :param query_terms: List of query terms to match against.
        :return: True if any term matches, False otherwise.
        """
        return any(term in labels for term in query_terms)

    def search(self, query_terms: list[str], match_all: bool) -> list[str]:
        """
        Search for images that match the given query terms(labels).

        :param query_terms: List of labels to search for.
        :param match_all: If True, return images that match all terms. 
                          Else, return images that match any term.
        :return: List of image paths that match the query.
        """
        matched_images = []
        all_images = self.index.get_all_images()

        for image_path, labels in all_images.items():
            if match_all and self.image_matches_all_terms(labels, query_terms):
                matched_images.append(image_path)
            elif not match_all and self.image_matches_any_term(labels, query_terms):
                matched_images.append(image_path)

        return matched_images

    def get_labels(self, image_path: str) -> list[str]:
        """
        Get object labels for the specified image.

        :param image_path: Path to the image.
        :return: List of labels associated with the image.
        """
        return list(self.index.get_labels(image_path))

    def get_image_labels(self, image_path: str) -> set[str]:
        """
        Detects objects in the image and returns their labels.

        :param image_path: Path to the image file.
        :return: Set of labels detected in the image.
        """
        return detect_objects(image_path)

    def get_database(self):
        """
        :return: Dictionary mapping image paths to sets of labels.
        """
        return self.index.database
