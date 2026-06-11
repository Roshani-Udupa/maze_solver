import unittest

from component import Point, Line, Cell, Maze


class MockWindow:
    def __init__(self):
        self.lines = []
        self.redraw_count = 0

    def draw_line(self, line, fill_color="black"):
        self.lines.append((line, fill_color))

    def redraw(self):
        self.redraw_count += 1


class TestMaze(unittest.TestCase):
    def test_point_positive_coordinates(self):
        p = Point(10, 20)
        self.assertEqual(p.x, 10)
        self.assertEqual(p.y, 20)

    def test_point_negative_coordinates(self):
        p = Point(-5, -10)
        self.assertEqual(p.x, -5)
        self.assertEqual(p.y, -10)

    def test_point_float_coordinates(self):
        p = Point(1.5, 2.75)
        self.assertEqual(p.x, 1.5)
        self.assertEqual(p.y, 2.75)

    def test_line_stores_endpoints(self):
        p1 = Point(0, 0)
        p2 = Point(5, 5)
        line = Line(p1, p2)
        self.assertIs(line.point1, p1)
        self.assertIs(line.point2, p2)

    def test_line_vertical(self):
        line = Line(Point(10, 0), Point(10, 100))
        self.assertEqual(line.point1.x, line.point2.x)

    def test_line_horizontal(self):
        line = Line(Point(0, 20), Point(100, 20))
        self.assertEqual(line.point1.y, line.point2.y)

    def test_cell_default_walls(self):
        cell = Cell(MockWindow())
        self.assertTrue(cell.has_left_wall)
        self.assertTrue(cell.has_right_wall)
        self.assertTrue(cell.has_top_wall)
        self.assertTrue(cell.has_bottom_wall)

    def test_cell_default_coordinates(self):
        cell = Cell(MockWindow())
        self.assertEqual(cell._Cell__x1, -1.0)
        self.assertEqual(cell._Cell__x2, -1.0)
        self.assertEqual(cell._Cell__y1, -1.0)
        self.assertEqual(cell._Cell__y2, -1.0)

    def test_cell_window_reference(self):
        win = MockWindow()
        cell = Cell(win)
        self.assertIs(cell._Cell__win, win)

    def test_draw_updates_coordinates(self):
        cell = Cell(MockWindow())
        cell.draw(10, 20, 30, 40)
        self.assertEqual(cell._Cell__x1, 10)
        self.assertEqual(cell._Cell__y1, 20)
        self.assertEqual(cell._Cell__x2, 30)
        self.assertEqual(cell._Cell__y2, 40)

    def test_draw_all_walls(self):
        win = MockWindow()
        cell = Cell(win)
        cell.draw(0, 0, 50, 50)
        self.assertEqual(len(win.lines), 4)

    def test_draw_no_walls(self):
        win = MockWindow()
        cell = Cell(win)
        cell.has_left_wall = False
        cell.has_right_wall = False
        cell.has_top_wall = False
        cell.has_bottom_wall = False
        cell.draw(0, 0, 50, 50)
        self.assertEqual(len(win.lines), 0)

    def test_draw_move_red(self):
        win = MockWindow()
        c1 = Cell(win)
        c2 = Cell(win)
        c1.draw(0, 0, 50, 50)
        c2.draw(50, 0, 100, 50)
        c1.draw_move(c2)
        self.assertEqual(win.lines[-1][1], "red")

    def test_draw_move_gray(self):
        win = MockWindow()
        c1 = Cell(win)
        c2 = Cell(win)
        c1.draw(0, 0, 50, 50)
        c2.draw(50, 0, 100, 50)
        c1.draw_move(c2, True)
        self.assertEqual(win.lines[-1][1], "gray")

    def test_draw_move_adds_line(self):
        win = MockWindow()
        c1 = Cell(win)
        c2 = Cell(win)
        c1.draw(0, 0, 50, 50)
        c2.draw(50, 0, 100, 50)
        before = len(win.lines)
        c1.draw_move(c2)
        self.assertEqual(len(win.lines), before + 1)

    def test_maze_creates_correct_columns(self):
        maze = Maze(0, 0, 3, 4, 20, 20, MockWindow())
        self.assertEqual(len(maze._Maze__cells), 4)

    def test_maze_creates_correct_rows(self):
        maze = Maze(0, 0, 3, 4, 20, 20, MockWindow())

        self.assertEqual(len(maze._Maze__cells[0]), 3)

    def test_maze_contains_cells(self):
        maze = Maze(0, 0, 2, 2, 20, 20, MockWindow())

        self.assertIsInstance(maze._Maze__cells[1][1], Cell)


if __name__ == "__main__":
    unittest.main()
