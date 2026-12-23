# GET包

# POST包(repeater重放时修改)

## 1、表单格式(x--www-form-urlencoded,最常用的登录包)
## 传统HTML表单提交,默认编码方式
```
POST /login HTTP/1.1
HOST: 192.168.0.0
User-Agent: Mozilla/5.0(Windows NT)
Content-Type: application/x-www-form-urlencoded
Content-Length: 27
Cookie: session=xxx

username=admin&password=123456
```

## 2、JSON格式(接口题常用)
## 现代RESTful API常用,结构化数据传输
```
POST /api/login HTTP/1.1
Host: 192.168.254.145
Content-Type: application/json
Content-Length: 42

{"username":"admin","password":"123456"}
```

## 3、文件上传multipart/form-data模板
```
POST /upload HTTP/1.1
HOST: 192.168.254.145
Content-Type: multipart/form-data; boundary=----WebKitFormBoundaryABC123

------WebKitFormBoundaryABC123
Content-Disposition: form-data; name="file"; filename="1.txt"
Content-Type: text/plain

<?php phpinfo();?>
------WebKitFormBoundaryABC123--
```