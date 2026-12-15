import unittest
from io import StringIO

from filter_vault import _copy_columns


class CopyColumnsTests(unittest.TestCase):
    def test_keeps_only_the_five_selected_columns(self) -> None:
        source = StringIO(
            "folder,favorite,type,name,notes,fields,reprompt,archivedDate,"
            "login_uri,login_username,login_password,login_totp\n"
            'home,1,login,"Shop, A",memo,color=red,0,,https://a.test,user1,pw1,otp1\n'
            "work,0,note,Note B,text,,0,,,,,\n"
        )
        expected = (
            "type,name,fields,login_uri,login_username\n"
            'login,"Shop, A",color=red,https://a.test,user1\n'
            "note,Note B,,,\n"
        )
        output = StringIO(newline=None)

        _copy_columns(source, output)

        self.assertEqual(output.getvalue(), expected)

    def test_rejects_missing_or_duplicate_required_columns(self) -> None:
        for header in (
            "type,name,fields,login_uri",
            "type,name,fields,login_uri,login_username,login_username",
        ):
            with self.subTest(header=header), self.assertRaises(ValueError):
                _copy_columns(StringIO(header), StringIO())

    def test_rejects_a_short_row_before_writing_the_password(self) -> None:
        source = StringIO(
            "type,name,fields,login_uri,login_username,login_password\n"
            "login,Shop,,https://a.test,pw1\n"
        )
        output = StringIO()

        with self.assertRaisesRegex(ValueError, "line 2"):
            _copy_columns(source, output)

        self.assertNotIn("pw1", output.getvalue())
