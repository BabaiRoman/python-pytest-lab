"""
Лабораторна робота №9 з дисципліни "Програмування на мові Python"
Тема роботи: Автоматизоване тестування ПЗ з використанням Pytest
Варіант: 2
Виконав: Бабай Роман Олексійович
Група: СУ-52
Форма навчання: Денна
"""

import pytest

from motor_driver import MotorDriver


def test_basic_functionality():
    driver = MotorDriver(3000)
    assert driver.calculate_power(220, 5) == 1100


def test_invalid_type_raises_error():
    driver = MotorDriver(3000)
    with pytest.raises(TypeError):
        driver.calculate_pwm("сто")


def test_invalid_value_raises_error():
    driver = MotorDriver(3000)
    with pytest.raises(ValueError):
        driver.calculate_pwm(-50)


@pytest.mark.parametrize(
    "input_value, expected_result",
    [
        (5.0, "NORMAL"),
        (10.0, "NORMAL"),
        (10.1, "WARNING"),
        (12.0, "WARNING"),
        (15.0, "WARNING"),
        (15.1, "CRITICAL_OVERLOAD"),
        (20.0, "CRITICAL_OVERLOAD"),
    ],
)
def test_with_parametrize(input_value, expected_result):
    driver = MotorDriver(3000)
    assert driver.check_overload(input_value) == expected_result


@pytest.fixture
def driver_2000():
    return MotorDriver(2000)


def test_scenario_1_with_fixture(driver_2000):
    assert driver_2000.calculate_pwm(1000) == 127


def test_scenario_2_with_fixture(driver_2000):
    assert driver_2000.calculate_pwm(0) == 0
