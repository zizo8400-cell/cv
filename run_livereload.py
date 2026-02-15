from livereload import Server
import os

root = r"d:/Projects/cv"
server = Server()
# watch common file types
server.watch(os.path.join(root, '*.html'))
server.watch(os.path.join(root, '*.css'))
server.watch(os.path.join(root, '*.js'))
server.watch(os.path.join(root, '*.svg'))

server.serve(root=root, host='127.0.0.1', port=5500, open_url_delay=1)
