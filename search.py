def search_white_only(node, x):
    # Nếu nút hiện tại là None hoặc màu đen → dừng lại
    if node is None or node.color == 'black':
        return None

    # Nếu tìm thấy giá trị x → trả về nút
    if node.value == x:
        return node

    # Nếu x nhỏ hơn giá trị hiện tại → tìm bên trái
    if x < node.value:
        return search_white_only(node.left, x)
    else:
        # Nếu x lớn hơn → tìm bên phải
        return search_white_only(node.right, x)
