from PIL import Image
from src.face_utils import detect_faces


def test_detect_faces_returns_expected_types():
    image = Image.new("RGB", (200, 200), color="white")
    result_image, results = detect_faces(image)

    assert result_image is not None
    assert isinstance(results, list)