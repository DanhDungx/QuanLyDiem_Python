import unittest
from src.main import tinh_diem_trung_binh, xep_loai


class TestQuanLyDiem(unittest.TestCase):

    def test_tinh_diem_trung_binh(self):
        self.assertEqual(tinh_diem_trung_binh(8.0, 7.0), 7.5)

    def test_xep_loai_gioi(self):
        self.assertEqual(xep_loai(8.5), "Gioi")

    
    def test_xep_loai_kha(self):
        self.assertEqual(xep_loai(7.0), "Kha")

    def test_xep_loai_trung_binh(self):
        self.assertEqual(xep_loai(5.5), "Trung binh")

    def test_xep_loai_yeu(self):
        self.assertEqual(xep_loai(4.0), "Yeu")


if __name__ == "__main__":
    unittest.main()
