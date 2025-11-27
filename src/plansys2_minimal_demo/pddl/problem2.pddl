(define (problem rooms-problem)
  (:domain rooms)

  (:objects
    room1 room2 room3 - room
  )

  (:init
    (robot_at room1)

    ;; The robot must follow these edges
    (connected room1 room2)
    (connected room2 room3)
  )

  ;; Goal: reach room3
  (:goal (robot_at room3))
)
