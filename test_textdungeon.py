import unittest
from pathlib import Path
from types import SimpleNamespace

from textdungeon import readroomfile, starthere


class FloorMessageTest(unittest.TestCase):
    def setUp(self):
        self.messages = []
        self.game = SimpleNamespace(roomdata=[], inventory=[], direction=0,
                                    printtobuf=self.messages.append)
        readroomfile(self.game, Path(__file__).with_name('sampledungeon.txt'))

    def test_initial_room(self):
        self.assertEqual(self.messages[-1], 'On the floor: lamp\n\n')

    def test_pick_up_last_item(self):
        starthere(self.game, 'p lamp')
        self.assertIn('There is nothing on the floor.', self.messages)
        self.assertEqual(self.game.inventory, ['lamp'])

    def test_drop_in_another_room(self):
        starthere(self.game, 'p lamp')
        starthere(self.game, 'f')
        starthere(self.game, 'd lamp')
        self.assertIn('On the floor: key, lamp', self.messages)
