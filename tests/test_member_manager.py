# 회원이 0, 1, >=2 지우고나서 비워져있는지, 지우고나서 -1한 값과 같은지
import pytest


member_test_case_wrong = [
    ("ad","ina11","admin11@admin.com"),
    ("admin12"," ","admin10@admin.com"),
    ("admin13","ina13","admin13"),
    ]

member_test_case_correct = [
    ("admin11","ina11","admin11@admin.com"),
    ("admin12","ina12","admin10@admin.com"),
    ("admin13","ina13","admin13@admin.com"),
    ]

# Senario None

def test_add_member_none(empty_manager):
    result = empty_manager.add_member("abc", "홍길동", "hong@test.com")
    assert result == True                          # 추가 성공
    assert empty_manager.count_members() == 1      # 회원수 == 1


def test_get_nonnexist_member(empty_manager):
    with pytest.raises(KeyError):
        empty_manager.get_member("user")


def test_remove_member_none(empty_manager):
    with pytest.raises(KeyError):                  # 없는 회원 삭제 → 실패
        empty_manager.remove_member("abc")


def test_count_members_none(empty_manager):
    assert empty_manager.count_members() == 0                          


# Senario One

# add_member_fail_cases
@pytest.mark.parametrize("name, id, email",member_test_case_wrong)
def test_add_member_in_one_fail(manager_with_one_member,name, id, email):
        with pytest.raises(ValueError):
            manager_with_one_member.add_member(name,id,email)

# add_member_success_cases
@pytest.mark.parametrize("name, id, email",member_test_case_correct)
def test_add_member_in_one_success(manager_with_one_member,name, id, email):
        prev_mem = manager_with_one_member.count_members()
        result = manager_with_one_member.add_member(name,id,email)
        assert result == True
        assert manager_with_one_member.count_members() == 2

# get_member
@pytest.mark.parametrize("id", ["admin0"])
def test_get_member_in_one(manager_with_one_member,id):
     assert manager_with_one_member.get_member(id)== manager_with_one_member.members[id]

# remove_member
@pytest.mark.parametrize("id", ["admin0"])
def test_remove_member_in_one(manager_with_one_member,id):
    prev_mem = manager_with_one_member.count_members()
    assert manager_with_one_member.remove_member(id)
    assert manager_with_one_member.count_members() == prev_mem-1

def test_count_members_none(manager_with_one_member):
    assert manager_with_one_member.count_members() == 1    



    # Senario 2+

# add_member_fail_cases
@pytest.mark.parametrize("name, id, email",member_test_case_wrong)
def test_add_member_in_many_fail(manager_with_many_member,name, id, email):
        with pytest.raises(ValueError):
            manager_with_many_member.add_member(name,id,email)

# add_member_success_cases
@pytest.mark.parametrize("name, id, email",member_test_case_correct)
def test_add_member_in_many_success(manager_with_many_member,name, id, email):
        prev_mem = manager_with_many_member.count_members()
        result = manager_with_many_member.add_member(name,id,email)
        assert result == True
        assert manager_with_many_member.count_members() == prev_mem + 1

# get_member
@pytest.mark.parametrize("id", ["admin1","admin2","admin3"])
def test_get_member_in_many(manager_with_many_member,id):
     assert manager_with_many_member.get_member(id)== manager_with_many_member.members[id]

# remove_member
@pytest.mark.parametrize("id", ["admin1","admin2","admin3"])
def test_remove_member_in_many(manager_with_many_member,id):
    prev_mem = manager_with_many_member.count_members()
    assert manager_with_many_member.remove_member(id)
    assert manager_with_many_member.count_members() == prev_mem-1

def test_count_members_many(manager_with_many_member):
    assert manager_with_many_member.count_members()   