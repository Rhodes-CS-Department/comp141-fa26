test = {
  'name': 'Question 4',
  'points': 1,
  'suites': [
    {
      'cases': [
        {
          'code': r"""
          >>> from cs1.notebooks import *
          >>> reload_functions("memory.py")
          >>> face_up = [[True, False, True],
          ...            [False, True, True]]
          >>> count_pairs(face_up)
          2
          >>> face_up = [[False, False, False, False],
          ...            [False, False, False, False],
          ...            [False, False, False, False]]
          >>> count_pairs(face_up)
          0
          >>> face_up = [[True, True, True, True],
          ...            [True, True, True, True],
          ...            [True, True, True, True]]
          >>> count_pairs(face_up)
          6
          >>> face_up = [[True, True],
          ...            [False, False],
          ...            [False, False]]
          >>> count_pairs(face_up)
          1
          >>> face_up = [[False, False],
          ...            [False, False],
          ...            [True, True]]
          >>> count_pairs(face_up)
          1
          >>> face_up = [[True, False, False, True],
          ...            [False, False, False, False]]
          >>> count_pairs(face_up)
          1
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
