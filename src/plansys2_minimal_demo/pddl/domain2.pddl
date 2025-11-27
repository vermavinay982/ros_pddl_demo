(define (domain rooms)
  (:requirements :strips :typing)
  (:types room)

  (:predicates
    (robot_at ?r - room)
    (connected ?a - room ?b - room)
  )

  (:action move
    :parameters (?from - room ?to - room)
    :precondition (and
        (robot_at ?from)
        (connected ?from ?to)
    )
    :effect (and
        (not (robot_at ?from))
        (robot_at ?to)
    )
  )
)
