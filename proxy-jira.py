#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Proxy local do app Planilha -> Jira.

Recebe as chamadas do app em http://127.0.0.1:PORTA e repassa ao Jira.
- Escuta so em 127.0.0.1 (o seu computador).
- So repassa caminhos /rest/api/ e so para a URL do Jira abaixo.
- Nao guarda nada: o cabecalho Authorization vem do app a cada chamada.
Uso: python proxy-jira.py [URL_DO_JIRA] [PORTA]
Requer Python 3, sem bibliotecas extras. Ctrl+C encerra.
"""
import sys, urllib.request, urllib.error
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlsplit

ALVO = (sys.argv[1] if len(sys.argv) > 1 else "").rstrip('/')
PORTA = int(sys.argv[2]) if len(sys.argv) > 2 else 8787
p = urlsplit(ALVO)
if not ALVO or not (p.scheme == 'https' or (p.scheme == 'http' and p.hostname in ('127.0.0.1', 'localhost'))):
    sys.exit('Informe a URL do Jira com https://, por exemplo: python proxy-jira.py https://suaempresa.atlassian.net')

def origem_ok(o):
    if o is None or o == 'null':          # app aberto como arquivo local
        return True
    u = urlsplit(o)
    return o == 'https://giovanipm.github.io' or (u.scheme == 'http' and u.hostname in ('127.0.0.1', 'localhost'))

class Repasse(BaseHTTPRequestHandler):
    def _cors(self):
        o = self.headers.get('Origin')
        self.send_header('Access-Control-Allow-Origin', o if o else '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, PUT, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Authorization, Content-Type, Accept')
        self.send_header('Access-Control-Max-Age', '600')
        self.send_header('Vary', 'Origin')

    def _negar(self, codigo, texto):
        corpo = texto.encode('utf-8')
        self.send_response(codigo)
        self._cors()
        self.send_header('Content-Type', 'text/plain; charset=utf-8')
        self.send_header('Content-Length', str(len(corpo)))
        self.end_headers()
        self.wfile.write(corpo)

    def do_OPTIONS(self):
        if not origem_ok(self.headers.get('Origin')):
            return self._negar(403, 'Origem nao permitida.')
        self.send_response(204)
        self._cors()
        self.end_headers()

    def _repassar(self):
        if not origem_ok(self.headers.get('Origin')):
            return self._negar(403, 'Origem nao permitida.')
        if not self.path.startswith('/rest/api/'):
            return self._negar(404, 'So caminhos /rest/api/ sao repassados.')
        tam = int(self.headers.get('Content-Length') or 0)
        corpo = self.rfile.read(tam) if tam else None
        cab = {'Accept': 'application/json'}
        for k in ('Authorization', 'Content-Type'):
            if self.headers.get(k):
                cab[k] = self.headers.get(k)
        req = urllib.request.Request(ALVO + self.path, data=corpo, headers=cab, method=self.command)
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                codigo, dados, tipo = r.status, r.read(), r.headers.get('Content-Type', 'application/json')
        except urllib.error.HTTPError as e:
            codigo, dados, tipo = e.code, e.read(), e.headers.get('Content-Type', 'application/json')
        except Exception as e:
            return self._negar(502, 'Falha ao falar com o Jira: %s' % e)
        self.send_response(codigo)
        self._cors()
        self.send_header('Content-Type', tipo)
        self.send_header('Content-Length', str(len(dados)))
        self.end_headers()
        self.wfile.write(dados)

    do_GET = _repassar
    do_POST = _repassar
    do_PUT = _repassar

    def log_message(self, fmt, *args):
        sys.stderr.write('%s %s\n' % (self.command, self.path))

if __name__ == '__main__':
    srv = ThreadingHTTPServer(('127.0.0.1', PORTA), Repasse)
    print('Proxy em http://127.0.0.1:%d -> %s (Ctrl+C encerra)' % (PORTA, ALVO))
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass
