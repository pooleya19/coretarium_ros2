#!/usr/bin/env bash

for i in {1..5}
do
    ssh-copy-id "husarion@192.168.0.10$i"
done