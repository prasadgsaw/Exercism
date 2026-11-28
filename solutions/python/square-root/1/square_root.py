def square_root(number):
    root = 1
    while root != number:
        if root * root == number:
            return root
        else:
            root += 1
    return root