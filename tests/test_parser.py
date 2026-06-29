import pytest
from services.parser_service import ParserService

def test_parse_single_page():
    html = """
    <html>
        <head><title>Test Page</title></head>
        <body>
            <h1 class="header">Hello World</h1>
            <p class="description">This is a test.</p>
        </body>
    </html>
    """
    
    selectors = {
        "heading": "h1.header",
        "desc": "p.description",
        "not_exist": ".fake-class"
    }
    
    result = ParserService.parse(html, "http://test.com", selectors)
    
    assert result.url == "http://test.com"
    assert result.title == "Test Page"
    assert result.data["heading"] == "Hello World"
    assert result.data["desc"] == "This is a test."
    assert result.data["not_exist"] is None

def test_parse_multiple():
    html = """
    <html>
        <body>
            <div class="item">
                <span class="name">Item 1</span>
                <span class="price">100</span>
            </div>
            <div class="item">
                <span class="name">Item 2</span>
                <span class="price">200</span>
            </div>
        </body>
    </html>
    """
    
    results = ParserService.parse_multiple(
        html,
        "http://test.com",
        ".item",
        {"name": ".name", "price": ".price"}
    )
    
    assert len(results) == 2
    assert results[0].data["name"] == "Item 1"
    assert results[0].data["price"] == "100"
    assert results[1].data["name"] == "Item 2"
    assert results[1].data["price"] == "200"
