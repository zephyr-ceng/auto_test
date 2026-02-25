from tests.test_baidu_page import TestBaidu

def main():
    results = TestBaidu().test_01_open_homepage()
    print(results)


if __name__ == "__main__":
    main()