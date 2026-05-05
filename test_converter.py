from converter_utils import resolve_output_path

def test_resolve_output_path_with_empty_output():
    input_path = "C:/Documents/My File.docx"
    output_path = ""
    expected = "C:/Documents/My File.md"
    assert resolve_output_path(input_path, output_path) == expected

def test_resolve_output_path_with_provided_output():
    input_path = "C:/Documents/My File.docx"
    output_path = "D:/Output/Result.md"
    expected = "D:/Output/Result.md"
    assert resolve_output_path(input_path, output_path) == expected
