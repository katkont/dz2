import types

class FlatIterator:

    def __init__(self, list_of_list):
        self.list_of_list = list_of_list
        self.cursor = 0
        self.item_cursor = 0

    def __iter__(self):
        self.cursor = 0
        self.item_cursor = 0
        return self

    def __next__(self):
        if self.cursor >= len(self.list_of_list):
            raise StopIteration

        if self.item_cursor >= len(self.list_of_list[self.cursor]):
            self.cursor += 1
            self.item_cursor = 0

            if self.cursor >= len(self.list_of_list):
                raise StopIteration

        item = self.list_of_list[self.cursor][self.item_cursor]
        self.item_cursor += 1

        return item

def test_1():

    list_of_lists_1 = [
        ['a', 'b', 'c'],
        ['d', 'e', 'f', 'h', False],
        [1, 2, None]
    ]

    for flat_iterator_item, check_item in zip(
            FlatIterator(list_of_lists_1),
            ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]
    ):

        assert flat_iterator_item == check_item

    assert list(FlatIterator(list_of_lists_1)) == ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]

def flat_generator(list_of_lists):

    for inner_list in list_of_lists:
        for item in inner_list:
            yield item

def test_2():

    list_of_lists_1 = [
        ['a', 'b', 'c'],
        ['d', 'e', 'f', 'h', False],
        [1, 2, None]
    ]

    for flat_iterator_item, check_item in zip(
            flat_generator(list_of_lists_1),
            ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]
    ):

        assert flat_iterator_item == check_item

    assert list(flat_generator(list_of_lists_1)) == ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]

    assert isinstance(flat_generator(list_of_lists_1), types.GeneratorType)

if __name__ == '__main__':
    test_1()
    test_2()