import unittest
from tree_node import TreeNode
from search import search_white_only

class TestWhiteTreeSearch(unittest.TestCase):

    def setUp(self):
        # Tạo cây mẫu cho tất cả test case
        self.root = TreeNode(10, 'white',
            left=TreeNode(5, 'white',
                left=TreeNode(3, 'black'),
                right=TreeNode(7, 'white')
            ),
            right=TreeNode(15, 'black',
                left=TreeNode(13, 'white'),
                right=TreeNode(17, 'white')
            )
        )

    def test_found_in_white_path(self):
        # Tìm giá trị tồn tại và nằm trên đường đi trắng
        result = search_white_only(self.root, 7)
        self.assertIsNotNone(result)
        self.assertEqual(result.value, 7)

    def test_blocked_by_black_node(self):
        # Tìm giá trị bị chặn bởi nút đen
        result = search_white_only(self.root, 13)
        self.assertIsNone(result)

    def test_not_found_value(self):
        # Tìm giá trị không tồn tại trong cây
        result = search_white_only(self.root, 99)
        self.assertIsNone(result)

    def test_search_root(self):
        # Tìm giá trị tại nút gốc
        result = search_white_only(self.root, 10)
        self.assertIsNotNone(result)
        self.assertEqual(result.value, 10)

    def test_black_root(self):
        # Trường hợp gốc là màu đen → không tìm được gì
        black_root = TreeNode(10, 'black',
            left=TreeNode(5, 'white'),
            right=TreeNode(15, 'white')
        )
        result = search_white_only(black_root, 5)
        self.assertIsNone(result)

if __name__ == '__main__':
    unittest.main()
