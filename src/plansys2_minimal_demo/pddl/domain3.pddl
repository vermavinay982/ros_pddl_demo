(define (domain rooms_plus)
  (:requirements :strips :typing)

  (:types room robot)

  (:predicates
    (robot_at ?r - robot ?l - room)
    (connected ?a - room ?b - room)
  )

  ;; Move along a connection
  (:action move
    :parameters (?r - robot ?from - room ?to - room)
    :precondition (and
      (robot_at ?r ?from)
      (connected ?from ?to)
    )
    :effect (and
      (not (robot_at ?r ?from))
      (robot_at ?r ?to)
    )
  )

  ;; Teleport — only available from special teleport hubs (kept simple)
  (:action teleport
    :parameters (?r - robot ?from - room ?to - room)
    :precondition (and
      (robot_at ?r ?from)
      ;; teleport hubs are encoded via specific connected facts in the problem
      (connected ?from ?to)
    )
    :effect (and
      (not (robot_at ?r ?from))
      (robot_at ?r ?to))
  )
)
