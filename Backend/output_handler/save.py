import os
import textwrap
import pandas as pd
from docx import Document
import uuid
from datetime import datetime
from typing import List, Dict, Union


class OutputSaver:
    def __init__(self, data: Dict[str, Union[str, List[str]]], subfolder_prefix: str = "output"):
        self.data = data
        self.subfolder_prefix = subfolder_prefix
        # Always save in Backend/based_output regardless of current working directory
        
        self.base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '../based_output'))
        self._cleanup_old_outputs(max_folders=5)
        self.output_dir = self._create_unique_folder()
        os.makedirs(self.output_dir, exist_ok=True)

    def _create_unique_folder(self) -> str:
        os.makedirs(self.base_dir, exist_ok=True)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        unique_id = uuid.uuid4().hex[:6]
        folder_name = f"{self.subfolder_prefix}_{timestamp}_{unique_id}"
        folder_path = os.path.join(self.base_dir, folder_name)
        os.makedirs(folder_path, exist_ok=True)
        return folder_path

    def save_all_formats(self):
        # self._save_raw_data()
        self._save_txt()
        # self._save_csv()
        self._save_docx()

    def _save_raw_data(self):
        path = os.path.join(self.output_dir, "data.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(str(self.data))
        return path

    def _save_txt(self):
        with open(os.path.join(self.output_dir, "output.txt"), "w", encoding="utf-8") as f:
            titles = self.data.get("titles", [])
            if isinstance(titles, str):
                f.write(titles + "\n\n")
            else:
                f.write("\n".join(titles) + "\n\n")

            for para in self.data.get("paragraphs", []):
                f.write(para + "\n")

    def _save_csv(self):
        paragraphs = self.data.get("paragraphs", [])
        pd.DataFrame(paragraphs, columns=["paragraphs"]).to_csv(
            os.path.join(self.output_dir, "output.csv"), index=False
        )

    def _save_docx(self):
        doc = Document()
        titles = self.data.get("titles", [])
        if isinstance(titles, str):
            doc.add_heading(titles, 0)
        elif isinstance(titles, list):
            for title in titles:
                doc.add_heading(title, 0)

        for para in self.data.get("paragraphs", []):
            doc.add_paragraph(para)

        doc.save(os.path.join(self.output_dir, "output.docx"))


    def _cleanup_old_outputs(self, max_folders=5):
        """
        Deletes the oldest folder in base_dir if number of subfolders exceeds `max_folders`.
        """
        if not os.path.exists(self.base_dir):
            return

        folders = [
            os.path.join(self.base_dir, d)
            for d in os.listdir(self.base_dir)
            if os.path.isdir(os.path.join(self.base_dir, d))
        ]

        if len(folders) > max_folders:
            # Sort by creation time (oldest first)
            folders.sort(key=os.path.getctime)

            oldest = folders[0]
            try:
                import shutil
                shutil.rmtree(oldest)
                print(f"[🗑️] Deleted oldest folder: {oldest}")
            except Exception as e:
                print(f"[⚠️] Failed to delete {oldest}: {e}")
