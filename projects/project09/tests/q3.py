test = {
  'name': 'Question 3',
  'points': 1,
  'suites': [
    {
      'cases': [
        {
          'code': r"""
          >>> from cs1.notebooks import *
          >>> reload_functions("memory.py")
          >>> face_up = [[True, True],
          ...            [True, True]]
          >>> all_face_up(face_up)
          True
          >>> face_up = [[True, True],
          ...            [True, False]]
          >>> all_face_up(face_up)
          False
          >>> face_up = [[False, True, True],
          ...            [True, True, True]]
          >>> all_face_up(face_up)
          False
          >>> face_up = [[True, False],
          ...            [True, True]]
          >>> all_face_up(face_up)
          False
          >>> face_up = [[True, True],
          ...            [True, True],
          ...            [True, True]]
          >>> all_face_up(face_up)
          True
          >>> face_up = [[True, True],
          ...            [True, True],
          ...            [True, False]]
          >>> all_face_up(face_up)
          False
          >>> face_up = [[True, True, True, True],
          ...            [True, True, True, False]]
          >>> all_face_up(face_up)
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
