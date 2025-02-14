use my_rust::modules::math::add;
use my_rust::modules::utils::multiply;

#[test]
fn test_math_addition() {
    assert_eq!(add(5, 10), 15);
}

#[test]
fn test_utils_multiply() {
    assert_eq!(multiply(6, 7), 42);
}

