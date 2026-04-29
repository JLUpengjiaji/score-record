import json
import os
import tempfile
import unittest
from unittest.mock import patch

import grade_recorder


class TestGradeRecorder(unittest.TestCase):

    def setUp(self):
        self.temp_file = tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False, encoding='utf-8')
        self.temp_file.close()
        self.original_data_file = grade_recorder.DATA_FILE
        grade_recorder.DATA_FILE = self.temp_file.name

    def tearDown(self):
        if os.path.exists(self.temp_file.name):
            os.unlink(self.temp_file.name)
        grade_recorder.DATA_FILE = self.original_data_file

    def test_load_data_empty_file(self):
        records = grade_recorder.load_data()
        self.assertEqual(records, [])

    def test_load_data_with_valid_data(self):
        test_data = [
            {"姓名": "张三", "课程": "数学", "分数": 90.5},
            {"姓名": "李四", "课程": "英语", "分数": 85.0}
        ]
        with open(self.temp_file.name, 'w', encoding='utf-8') as f:
            json.dump(test_data, f, ensure_ascii=False)

        records = grade_recorder.load_data()
        self.assertEqual(len(records), 2)
        self.assertEqual(records[0]["姓名"], "张三")
        self.assertEqual(records[1]["分数"], 85.0)

    def test_load_data_with_invalid_json(self):
        with open(self.temp_file.name, 'w', encoding='utf-8') as f:
            f.write("这不是有效的JSON")

        records = grade_recorder.load_data()
        self.assertEqual(records, [])

    def test_save_data(self):
        test_records = [
            {"姓名": "王五", "课程": "物理", "分数": 92.0}
        ]
        result = grade_recorder.save_data(test_records)
        self.assertTrue(result)

        with open(self.temp_file.name, 'r', encoding='utf-8') as f:
            loaded = json.load(f)
        self.assertEqual(len(loaded), 1)
        self.assertEqual(loaded[0]["姓名"], "王五")

    def test_save_data_empty_records(self):
        result = grade_recorder.save_data([])
        self.assertTrue(result)

        with open(self.temp_file.name, 'r', encoding='utf-8') as f:
            loaded = json.load(f)
        self.assertEqual(loaded, [])


class TestAddRecord(unittest.TestCase):

    def setUp(self):
        self.temp_file = tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False, encoding='utf-8')
        self.temp_file.close()
        self.original_data_file = grade_recorder.DATA_FILE
        grade_recorder.DATA_FILE = self.temp_file.name

    def tearDown(self):
        if os.path.exists(self.temp_file.name):
            os.unlink(self.temp_file.name)
        grade_recorder.DATA_FILE = self.original_data_file

    def test_add_record_valid_input(self):
        records = []
        inputs = ['张三', '数学', '95.5']

        with patch('builtins.input', side_effect=inputs):
            records = grade_recorder.add_record(records)

        self.assertEqual(len(records), 1)
        self.assertEqual(records[0]["姓名"], "张三")
        self.assertEqual(records[0]["课程"], "数学")
        self.assertEqual(records[0]["分数"], 95.5)

    def test_add_record_empty_name(self):
        records = []
        inputs = ['']

        with patch('builtins.input', side_effect=inputs):
            records = grade_recorder.add_record(records)

        self.assertEqual(len(records), 0)

    def test_add_record_empty_course(self):
        records = []
        inputs = ['李四', '', '80']

        with patch('builtins.input', side_effect=inputs):
            records = grade_recorder.add_record(records)

        self.assertEqual(len(records), 0)

    def test_add_record_invalid_score(self):
        records = []
        inputs = ['王五', '英语', 'abc']

        with patch('builtins.input', side_effect=inputs):
            records = grade_recorder.add_record(records)

        self.assertEqual(len(records), 0)

    def test_add_record_score_out_of_range_low(self):
        records = []
        inputs = ['赵六', '物理', '-10']

        with patch('builtins.input', side_effect=inputs):
            records = grade_recorder.add_record(records)

        self.assertEqual(len(records), 0)

    def test_add_record_score_out_of_range_high(self):
        records = []
        inputs = ['钱七', '化学', '105']

        with patch('builtins.input', side_effect=inputs):
            records = grade_recorder.add_record(records)

        self.assertEqual(len(records), 0)


class TestSearchRecords(unittest.TestCase):

    def test_search_records_found(self):
        records = [
            {"姓名": "张三", "课程": "数学", "分数": 90.0},
            {"姓名": "张三", "课程": "英语", "分数": 85.0},
            {"姓名": "李四", "课程": "数学", "分数": 95.0}
        ]

        with patch('builtins.input', return_value='张三'):
            # 由于 search_records 只打印结果不返回，我们主要测试不会抛出异常
            grade_recorder.search_records(records)

    def test_search_records_not_found(self):
        records = [
            {"姓名": "张三", "课程": "数学", "分数": 90.0}
        ]

        with patch('builtins.input', return_value='不存在的人'):
            grade_recorder.search_records(records)

    def test_search_records_empty_name(self):
        records = [
            {"姓名": "张三", "课程": "数学", "分数": 90.0}
        ]

        with patch('builtins.input', return_value=''):
            grade_recorder.search_records(records)

    def test_search_records_empty_records(self):
        records = []

        with patch('builtins.input', return_value='张三'):
            grade_recorder.search_records(records)


class TestDeleteRecord(unittest.TestCase):

    def setUp(self):
        self.temp_file = tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False, encoding='utf-8')
        self.temp_file.close()
        self.original_data_file = grade_recorder.DATA_FILE
        grade_recorder.DATA_FILE = self.temp_file.name

    def tearDown(self):
        if os.path.exists(self.temp_file.name):
            os.unlink(self.temp_file.name)
        grade_recorder.DATA_FILE = self.original_data_file

    def test_delete_record_valid(self):
        records = [
            {"姓名": "张三", "课程": "数学", "分数": 90.0},
            {"姓名": "李四", "课程": "英语", "分数": 85.0}
        ]

        inputs = ['1']  # 删除第一个记录

        with patch('builtins.input', side_effect=inputs):
            records = grade_recorder.delete_record(records)

        self.assertEqual(len(records), 1)
        self.assertEqual(records[0]["姓名"], "李四")

    def test_delete_record_cancel(self):
        records = [
            {"姓名": "张三", "课程": "数学", "分数": 90.0}
        ]

        inputs = ['0']  # 取消删除

        with patch('builtins.input', side_effect=inputs):
            records = grade_recorder.delete_record(records)

        self.assertEqual(len(records), 1)

    def test_delete_record_invalid_index(self):
        records = [
            {"姓名": "张三", "课程": "数学", "分数": 90.0}
        ]

        inputs = ['5']  # 无效的序号

        with patch('builtins.input', side_effect=inputs):
            records = grade_recorder.delete_record(records)

        self.assertEqual(len(records), 1)

    def test_delete_record_empty_records(self):
        records = []

        with patch('builtins.input', return_value='1'):
            records = grade_recorder.delete_record(records)

        self.assertEqual(len(records), 0)


class TestCalculateAverage(unittest.TestCase):

    def test_calculate_average_multiple_students(self):
        records = [
            {"姓名": "张三", "课程": "数学", "分数": 90.0},
            {"姓名": "张三", "课程": "英语", "分数": 80.0},
            {"姓名": "李四", "课程": "数学", "分数": 95.0}
        ]

        # 由于 calculate_average 只打印结果不返回，我们主要测试不会抛出异常
        grade_recorder.calculate_average(records)

    def test_calculate_average_empty_records(self):
        records = []
        grade_recorder.calculate_average(records)


if __name__ == '__main__':
    unittest.main()
