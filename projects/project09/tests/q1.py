test = {
  'name': 'Question 1',
  'points': 1,
  'suites': [
    {
      'cases': [
        {
          'code': r"""
          >>> from cs1.notebooks import *
          >>> reload_functions("memory.py")
          >>> cards = [["A", "B", "A"],
          ...          ["C", "B", "C"]]
          >>> face_up = [[True, False, True],
          ...            [False, False, False]]
          >>> print_board(cards, face_up)
          A ? A 
          ? ? ? 
          >>> cards = [["A", "B"],
          ...          ["B", "A"]]
          >>> face_up = [[False, False],
          ...            [False, False]]
          >>> print_board(cards, face_up)
          ? ? 
          ? ? 
          >>> cards = [["D", "A", "C", "B"],
          ...          ["B", "C", "A", "D"]]
          >>> face_up = [[True, True, True, True],
          ...            [True, True, True, True]]
          >>> print_board(cards, face_up)
          D A C B 
          B C A D 
          >>> cards = [["A", "B"],
          ...          ["C", "A"],
          ...          ["B", "C"]]
          >>> face_up = [[False, True],
          ...            [True, False],
          ...            [False, False]]
          >>> print_board(cards, face_up)
          ? B 
          C ? 
          ? ? 
          >>> cards = [["A", "B"],
          ...          ["B", "A"]]
          >>> face_up = [[True, False],
          ...            [False, True]]
          >>> print_board(cards, face_up)
          A ? 
          ? A 
          >>> face_up == [[True, False],
          ...             [False, True]]
          True
          """,
          'hidden': False,
          'locked': False,
        }
      ],
      'scored': True,
      'setup': '',
      'teardown': '',
      'type': 'doctest'
    }
  ]
}
