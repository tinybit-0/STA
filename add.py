from Calculator import add
def test_add():
    resultt = add(2, 3)
    print(resultt)
    assert add(2, 3) == 5
