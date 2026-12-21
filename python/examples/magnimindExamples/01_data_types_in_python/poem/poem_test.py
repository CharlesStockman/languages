from poem import Poem
import unittest


class TestPoemClass(unittest.TestCase):
    def setUp(self):
        self.poem = Poem()
        self.POEM_LINE_COUNT = 11

        # '''\      Need so new newline is introduced in the beginning of the string
        self.expected_poem = '''\
Deep into that darkness peering,
Long I stood there, wondering, fearing,
Doubting, dreaming dreams no mortals
Ever dared to dream before;
But the silence was unbroken,
And the stillness gave no token,
And the only word there spoken
Was the whispered word, "Lenore!"
This I whispered, and an echo
Murmured back the word, "Lenore!"
Merely this, and nothing more.'''.splitlines()

    def test_load_data(self):
        poem_as_list = self.poem.get_poem()
        self.assertEqual(len(poem_as_list), self.POEM_LINE_COUNT)

    def test_get_poem(self):
        poem_as_list = self.poem.get_poem()
        self.assertListEqual(self.expected_poem, poem_as_list)

    def test_repr_(self):
        human_readable_str = self.poem.__repr__()

        self.assertEqual(len(human_readable_str.splitlines()), 3)
        self.assertEqual(human_readable_str.splitlines()[
                         0], "The Poem contains " + str(self.POEM_LINE_COUNT) + " lines")
        self.assertEqual(human_readable_str.splitlines()[
                         1], "The first line is " + self.expected_poem[0])
        self.assertEqual(human_readable_str.splitlines()[
                         2], "The last  line is " + self.expected_poem[-1])

    def test_len_(self):
        self.assertEqual(len(self.poem.get_poem()), self.POEM_LINE_COUNT)

    def test_str(self):
        self.assertEqual(str(self.expected_poem), str(self.poem.get_poem()))


if __name__ == '__main__':
    unittest.main()
