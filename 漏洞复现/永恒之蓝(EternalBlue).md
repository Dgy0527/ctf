# 1、关于漏洞
## 编号 :MS17-010(微软官方安全公告编号)
## 类型 :远程代码执行(RCE,Remote Code Execution)
## 影响协议 :SMBv1(Server Message Block version 1,服务器消息块协议第一版);局域网文件共享和打印机共享的通信协议
## 风险 :高危/严重
## 影响范围 :Windows NT系列操作系统(Windows XP、7、8,Server 2003、2008、2012等)
## 利用端口 :TCP 445、139
## 原理 :利用SMBv1协议特制请求时的缓冲区溢出漏洞,攻击者无需用户名密码即可远程控制目标
## 危害 
### (1)系统完全被控 :获取系统级最高权限
### (2)植入恶意软件 :如勒索病毒、挖矿木马、后门等
### (3)蠕虫式传播 :可在内网中自我复制传播
## 著名事件 :WannaCry勒索病毒、NotPetya勒索病毒
## 防护 
### (1)安装补丁
### (2)关闭端口 :在防火墙禁用135、139、445端口的外部访问
### (3)升级协议 :禁用老旧的SMBv1协议,升级至SMBv2或v3


# 2、配置win7
## 这里win7的ip为192.168.254.130
![alt text](../img-4/image-21.png)
## 关闭防火墙
![alt text](../img-4/image-19.png)
## 关闭自动更新
![alt text](../img-4/image-20.png)
## 检查是否开启445、139端口,因为这两个端口是漏洞利用的关键
## `netstat -ano | findstr "445"`
## `netstat -ano | findstr "139"`
![alt text](../img-4/image-24.png)
## 检查win7配置以及是否打了补丁(MS17-010的补丁为KB4012212或KB4012215),可以看到还没有打补丁
## `systeminfo`
![alt text](../img-4/image-22.png)
## 也可以用下面这条命令查看,没有输出说明未打补丁
## `wmic qfe get hotfixid | find "KB4012212"`
![alt text](../img-4/image-23.png)
```
 其他系统补丁编号
Windows Vista / Server 2008：KB4012598
Windows 8.1 / Server 2012 R2：KB4012213或KB4012216
Windows Server 2012：KB4012214或KB4012217
Windows 10 1507：KB4012606
Windows 10 1511：KB4013198
Windows 10 1607 / Server 2016：KB4013429
```