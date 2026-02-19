from pathlib import Path

from fastapi import APIRouter, HTTPException
from paddleocr import PaddleOCR
from pydantic import BaseModel

ocr = PaddleOCR(
    use_doc_orientation_classify=True,
    use_doc_unwarping=True,
    use_textline_orientation=False,
    return_word_box=True,
    lang="ru",
    device="gpu"
)
router = APIRouter(prefix="/ocr", tags=["OCR"])


class FolderRequest(BaseModel):
    folder_path: str


@router.post(
    "/predict-by-folder",
    summary="Получить текст из файла фото",
    # response_model=RestfulModel
)
async def predict_by_folder(request: FolderRequest):
    folder = Path(request.folder_path)
    if not folder.exists() or not folder.is_dir():
        raise HTTPException(status_code=404, detail="Folder not found")
    files = [str(f) for f in folder.iterdir()]
    results = ocr.predict(input=files)
    print(results)
    return [
        {
            "image_id": i,
            "texts": res["rec_texts"],
            "scores": [round(float(s), 4) for s in res["rec_scores"]],
        }
        for i, res in enumerate(results)
    ]
