(define (problem rooms_plus_problem)
  (:domain rooms_plus)

  (:objects
    room1 room2 room3 - room
    r1 r2 - robot
  )

  (:init
    ;; robot starting positions
    (robot_at r1 room1)
    (robot_at r2 room3)

    ;; Connectivity graph (directed edges)
    (connected room1 room2)
    (connected room2 room3)
    (connected room3 room1)   ;; loop back

    ;; Add a teleport shortcut only between room1 and room3 (planner may choose it)
    (connected room1 room3)
  )

  ;; Goals: have r1 reach room3 and r2 visit room2 (two independent goals)
  (:goal (and
    (robot_at r1 room3)
    (robot_at r2 room2)
  ))
)
