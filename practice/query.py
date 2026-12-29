"""The query tool of this course: a page in your browser with a query box.

    python query.py          opens the page; your tables are in course.duckdb
    python query.py fresh    throws course.duckdb away and builds all tables again

It answers on your own computer only. Ctrl+C in the terminal ends it.
"""
import datetime
import decimal
import json
import os
import secrets
import sys
import webbrowser
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATABASE = HERE / "course.duckdb"
PORT = 8471
MOST_ROWS = 200


def open_database(path=DATABASE, fresh=False):
    """Opens the database, and builds the tables when it is new."""
    import duckdb
    os.chdir(HERE)                      # so that 'data/hospitals.csv' is found
    if fresh and path != ":memory:":
        Path(path).unlink(missing_ok=True)
    new = path == ":memory:" or not Path(path).exists()
    con = duckdb.connect(str(path))
    if new:
        con.execute((HERE / "tables.sql").read_text(encoding="utf-8"))
    return con


def as_text(value):
    if value is None:
        return None
    if isinstance(value, (datetime.date, datetime.datetime, decimal.Decimal)):
        return str(value)
    return value if isinstance(value, (int, float, str, bool)) else str(value)


def run(con, text):
    """Runs everything in the query box, one statement after the other. Shows the last answer."""
    import duckdb
    inside = False
    answer = {"columns": [], "rows": [], "count": 0, "said": "Nothing to run."}
    try:
        for statement in con.extract_statements(text):
            word = statement.query.strip().split(None, 1)[0].lower().rstrip(";")
            cursor = con.execute(statement)
            inside = True if word == "begin" else False if word in ("commit", "rollback") else inside
            rows = cursor.fetchall() if cursor.description else []
            names = [column[0] for column in cursor.description or []]
            changed = word in ("insert", "delete", "update")
            if names and not (changed or word in ("create", "begin", "commit", "rollback", "drop")):
                answer = {"columns": names, "rows": [[as_text(v) for v in row] for row in rows[:MOST_ROWS]],
                          "count": len(rows), "said": ""}
            else:
                said = f"{rows[0][0]} rows" if changed and rows else "done"
                answer = {"columns": [], "rows": [], "count": 0, "said": f"{word}: {said}"}
        if inside:
            con.execute("rollback")
            answer = {"columns": [], "rows": [], "count": 0,
                      "said": "There was a BEGIN and no COMMIT, so everything since BEGIN was undone."}
        return answer
    except duckdb.Error as error:
        message = str(error)
        if inside:
            con.execute("rollback")
            message += "\n\nEverything since BEGIN was undone."
        return {"error": message}


def tables(con):
    found = con.execute("select table_name, string_agg(column_name, ', ' order by ordinal_position) "
                        "from information_schema.columns group by table_name order by table_name").fetchall()
    return [{"name": name, "columns": columns} for name, columns in found]


PAGE = """<!doctype html><html lang="en"><meta charset="utf-8"><title>Query tool</title>
<style>
body{font:16px/1.45 system-ui,sans-serif;margin:0;display:grid;grid-template-columns:270px 1fr;min-height:100vh;color:#1c2430}
nav{background:#f2f4f7;padding:16px;overflow:auto;max-height:100vh;box-sizing:border-box;position:sticky;top:0}
nav h2,main h1{font-size:18px;margin:0 0 8px}nav button{display:block;border:0;background:none;padding:3px 0;font:inherit;color:#0b57a4;cursor:pointer;text-align:left}
nav small{display:block;color:#586273;margin-bottom:6px}main{padding:16px 24px;min-width:0}
textarea{width:100%;height:210px;box-sizing:border-box;font:16px/1.5 ui-monospace,Consolas,monospace;padding:10px}
#run{font:inherit;padding:8px 22px;margin:8px 0;background:#0b57a4;color:#fff;border:0;border-radius:5px;cursor:pointer}
table{border-collapse:collapse}th,td{border:1px solid #ccd3dc;padding:4px 10px;text-align:left}th{background:#f2f4f7}
.empty{color:#8a5a00;font-style:italic}pre.error{background:#fdecea;border-left:4px solid #b3261e;padding:10px;white-space:pre-wrap}
#out{overflow:auto}</style>
<nav><h2>Tables</h2><div id="tables"></div></nav>
<main><h1><label for="box">Query box</label></h1>
<textarea id="box" spellcheck="false" autocapitalize="off" autocomplete="off">SELECT name, rating
FROM hospitals</textarea>
<button id="run">Run</button> or Ctrl and Enter <p id="said" role="status"></p><div id="out"></div></main>
<script>
const KEY="@@KEY@@",box=document.getElementById("box"),out=document.getElementById("out"),said=document.getElementById("said");
function add(parent,tag,text,cls){const e=document.createElement(tag);if(text!==undefined)e.textContent=text;if(cls)e.className=cls;parent.append(e);return e}
async function ask(path,body){const r=await fetch(path,{method:"POST",headers:{"Content-Type":"application/json","X-Course-Key":KEY},body:JSON.stringify(body)});return r.json()}
async function list(){const t=await ask("/tables",{}),n=document.getElementById("tables");n.textContent="";
 for(const x of t){add(n,"button",x.name).onclick=()=>{box.value="SELECT *\\nFROM "+x.name;go()};add(n,"small",x.columns)}}
async function go(){out.textContent="";said.textContent="Running ...";let a;
 try{a=await ask("/run",{text:box.value})}catch(e){said.textContent="No answer. Is query.py still running in the terminal?";return}
 if(a.error){said.textContent="The tool answers with an error:";add(out,"pre",a.error,"error");return}
 said.textContent=a.said||(a.count+(a.count===1?" row":" rows")+(a.count>a.rows.length?", the first "+a.rows.length+" are shown":""));
 if(a.columns.length){const t=add(out,"table"),h=add(t,"tr");a.columns.forEach(c=>add(h,"th",c));
  a.rows.forEach(r=>{const l=add(t,"tr");r.forEach(v=>v===null?add(l,"td","NULL","empty"):add(l,"td",String(v)))})}
 list()}
document.getElementById("run").onclick=go;box.onkeydown=e=>{if((e.ctrlKey||e.metaKey)&&e.key==="Enter"){e.preventDefault();go()}};list();
</script></html>"""


class Tool(BaseHTTPRequestHandler):
    con = None
    key = secrets.token_hex(16)         # only the page that this program made may ask

    def log_message(self, *_):
        pass

    def reply(self, code, body, kind="application/json"):
        data = body.encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", kind + "; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(data)

    def local(self):
        return self.headers.get("Host") in (f"127.0.0.1:{PORT}", f"localhost:{PORT}")

    def do_GET(self):
        if not self.local() or self.path != "/":
            return self.reply(404, "{}")
        self.reply(200, PAGE.replace("@@KEY@@", self.key), "text/html")

    def do_POST(self):
        body = self.rfile.read(int(self.headers.get("Content-Length") or 0))
        if not self.local() or self.headers.get("X-Course-Key") != self.key:
            return self.reply(403, "{}")
        if self.path == "/tables":
            return self.reply(200, json.dumps(tables(self.con)))
        if self.path == "/run":
            return self.reply(200, json.dumps(run(self.con, json.loads(body)["text"])))
        self.reply(404, "{}")


def main():
    try:
        import duckdb
    except ImportError:
        sys.exit("duckdb is missing. Type: python -m pip install duckdb==1.5.6   (on a Mac: python3)")
    try:
        Tool.con = open_database(fresh="fresh" in sys.argv[1:])
        server = HTTPServer(("127.0.0.1", PORT), Tool)
    except (duckdb.IOException, OSError) as error:
        sys.exit("The query tool can't start. It is probably running already in another terminal window.\n"
                 f"The computer says: {error}")
    address = f"http://127.0.0.1:{PORT}"
    print(f"The query tool is open at {address}. Ctrl+C ends it.", flush=True)
    webbrowser.open(address)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("Closed.")
    finally:
        Tool.con.close()


if __name__ == "__main__":
    main()
