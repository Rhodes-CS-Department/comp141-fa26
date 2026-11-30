test = {
  'name': 'Question 2',
  'points': 1,
  'suites': [
    {
      'cases': [
        {
          'code': r"""
          >>> from cs1.notebooks import *
          >>> reload_functions("memory.py")
          >>> face_up = [[True, False, False],
          ...            [False, False, True]]
          >>> is_valid_pick(face_up, 0, 1)
          True
          >>> is_valid_pick(face_up, 1, 1)
          True
          >>> is_valid_pick(face_up, 0, 0)
          False
          >>> is_valid_pick(face_up, 1, 2)
          False
          >>> is_valid_pick(face_up, 2, 0)
          False
          >>> is_valid_pick(face_up, 0, 3)
          False
          >>> is_valid_pick(face_up, -1, 0)
          False
          >>> is_valid_pick(face_up, 0, -1)
          False
          >>> face_up = [[False, False],
          ...            [False, False],
          ...            [False, False]]
          >>> is_valid_pick(face_up, 2, 1)
          True
          >>> is_valid_pick(face_up, 1, 2)
          False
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
