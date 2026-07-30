#!/usr/bin/env bash

for i in {1..5}
do
    ssh -qt "husarion@192.168.0.10$i" 'bash -ic "source /home/husarion/.bashrc ; /home/husarion/ros_driver_start.sh"' ; echo "> Started rosbot$i."
done

wait