(define (domain rooms)
  (:requirements :strips :typing)
  (:types room)
  (:predicates (robot_at ?r - room))

  (:action move
    :parameters (?from - room ?to - room)
    :precondition (robot_at ?from)
    :effect (and (not (robot_at ?from)) (robot_at ?to)))
)
