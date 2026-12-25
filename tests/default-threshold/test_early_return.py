def test_conditional_return_before_assertion():
    if not should_validate:
        return
    assert payment_is_valid()
