import pytest
from apps.member_manager import MemberManager

@pytest.fixture()
def empty_manager():    # 회원이 없는 상태
    manager = MemberManager()
    return manager

@pytest.fixture()   # 회원이 한 명만 있는 상태
def manager_with_one_member():
    manager = MemberManager()
    manager.add_member("admin0","ina0","admin0@admin.com")
    return manager

@pytest.fixture(scope="module") # 회원이 여러명만 있는 상태
def manager_with_many_member():
    manager = MemberManager()
    manager.add_member("admin1","ina1","admin1@admin.com")
    manager.add_member("admin2","ina2","admin2@admin.com")
    manager.add_member("admin3","ina3","admin3@admin.com")
    return manager


# def pytest_generate_tests(metafunc): # 이름이 정해져있음
#     if "ADMIN0" in metafunc.fixturenames:
#          metafunc.parametrize("ADMIN0","admin0")