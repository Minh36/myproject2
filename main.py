from tree_node import TreeNode
from search import search_white_only

def build_sample_tree():
    # Tạo cây nhị phân tìm kiếm với màu sắc
    return TreeNode(10, 'white',
        left=TreeNode(5, 'white',
            left=TreeNode(3, 'black'),
            right=TreeNode(7, 'white')
        ),
        right=TreeNode(15, 'black',
            left=TreeNode(13, 'white'),
            right=TreeNode(17, 'white')
        )
    )

if __name__ == "__main__":
    root = build_sample_tree()
    target = int(input("Nhập giá trị cần tìm: "))
    result = search_white_only(root, target)

    if result:
        print(f"✅ Tìm thấy: {result}")
    else:
        print("❌ Không tìm thấy giá trị trong các nút màu trắng.")
