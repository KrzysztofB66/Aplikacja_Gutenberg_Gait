import pandas as pd
import numpy as np

def find_first_maximum(v_force, strike_index):
    first_index = float('inf')
    first_maximum = float('-inf')

    for k in range(strike_index , strike_index + 60):
        current_sample = v_force[k]

        if current_sample > first_maximum:
            first_maximum = current_sample
            first_index = k

        check_range = 12
        check_step = 4

        # Sprawdzanie czy nie wyjdzie z zakresu danych
        if k + check_step + check_range >= len(v_force):
            break

        descend_check = v_force[k + check_step: k + check_step + check_range] - v_force[k: k + check_range]
        if np.sum(descend_check >= 5):
            first_maximum = current_sample
            first_index = k

        t = None
        if np.any(descend_check < -18):
            t = np.argmax(descend_check < -18)

        if t is not None:
            first_maximum = v_force[k + t + check_step]
            first_index = k + t + check_step

        if current_sample < v_force[k + 10]:
            first_maximum = current_sample
            first_index = k

        if k > (first_index + 10):
            break

    return first_maximum, first_index


def find_second_maximum(v_force, strike_index):
    second_index = float('inf')
    second_maximum = float('-inf')

    for k in range(len(v_force) -2, strike_index + 60, -1):
        current_sample = v_force[k]

        if current_sample > second_maximum:
            second_maximum = current_sample
            second_index = k

        check_range = 12
        check_step = 4

        if k - check_step - check_range < 0:
            break

        if current_sample < v_force[k - 10]:
            second_maximum = current_sample
            second_index = k

        if second_index != float('inf') and k < (second_index - 10):
            break

    return second_maximum, second_index


def find_minimum_between_max(v_force, first_max, second_max):

    min_value = float('inf')
    min_index = float('-inf')

    for k in range(first_max + 1, second_max):
        current_sample = v_force[k]

        if current_sample < min_value:
            min_value = current_sample
            min_index = k

        if k + 10 < second_max and current_sample < v_force[k + 10]:
            break

    return min_value, min_index
