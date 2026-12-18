# 先配置virtualbox的网卡再做题
## 首先是virutalbox的网卡配置,这里需要配置两个网卡(Host-Only、NAT)
## Host-Only(eth0) :192.168.56.1(自动分配的)
![alt text](../img-3/image-40.png)
## NAT(eth1) :10.0.2.0(自动分配的)
![alt text](../img-3/image-41.png)
## 然后是kali内的网卡配置,也是两个网卡
## 网卡1 :NAT
![alt text](../img-3/image-42.png)
## 网卡2 :Host-Only
![alt text](../img-3/image-43.png)
## `ipconfig`或`ip a`查看kali配置,看是否有192和10开头的ip,如果没有可能是网卡没拿到ip或租约过期,用dhclient刷新重新获取ip
## `apt update`
## `apt install isc-dhcp-client`
![alt text](../img-3/image-44.png)
## `which dhclient`
![alt text](../img-3/image-45.png)
## `dhclient -v eth0`
![alt text](../img-3/image-46.png)
## 这里我用cmd打开ssh连接kali

# 1、信息收集
## 扫描kali内网同网段存活主机,这里靶机的ip为192.168.56.101(100是VB内置DCHP服务器)
## `arp-scan -l --interface=eth0`
![alt text](../img-3/image-47.png)
![alt text](../img-3/image-48.png)

## nmap靶机ip发现开放了80端口和apache服务
## `nmap -A 192.168.56.101`
![alt text](../img-3/image-49.png)
## 开启kali的apache服务,我这里是开启的状态
![alt text](../img-4/image-1.png)
## 访问80端口,发现一个blog页面
![alt text](../img-3/image-50.png)

# 2、目录扫描
## 在页面中没有什么发现,去扫描网站的目录,这里用dirb扫描后没有发现什么有用的目录(/usr/share/dirb/wordlists/common.txt)
## `dirb http://192.168.56.101`
![alt text](../img-4/image-2.png)
## 换dirsearch扫还是没扫出什么(usr/share/wordlists/dirbuster/directory-list-2.3-medium.txt)
## `dirsearch -u http://192.168.56.101 -e php,html,txt -w /usr/share/wordlists/dirbuster/directory-2.3-medium.txt -t 50 --exclude-status=403,404`
![alt text](../img-4/image-3.png)
## 换成gobuster扫,发现一个exploit.html目录(/usr/share/wordlists/dirbuster/directory-list-2.3-medium.txt)
## `gobuster dir -u http://192.168.56.101 -w /usr/share/wordlists/dirbuster/directory-list-2.3-medium.txt -x php,html`
其实这里应该把txt加进去的gobuster dir -u http://192.168.56.101 -w /usr/share/wordlists/dirbuster/directory-list-2.3-medium.txt -x php,html,txt
![alt text](../img-4/image-4.png)
## 发现一个文件上传页面
![alt text](../img-4/image-5.png)
## 这里我上传了png,发现跳转到localhost
![alt text](../img-4/image-7.png)
## F12查看源码,发现csrf漏洞,form标签action属性写死为localhost
![alt text](../img-4/image-8.png)
## 将localhost换为靶机ip
![alt text](../img-4/image-9.png)
## 发现回显部分flag
![alt text](../img-4/image-6.png)

## 其实前面扫目录的时候应该还有一个/enter_network目录,但应该是字典强度的问题没有扫出来,这里参考佬的writeup(https://www.cnblogs.com/hirak0/articles/18109013)
![alt text](../img-4/image-10.png)
## 访问/enter_network发现一个登录框,用burpsuite抓包后发现返回包里的role字段有`%25`(%)而且`Content-Type`字段也有提示,猜测是不是有加密
![alt text](../img-4/image-11.png)
## 看到`%`先url解码,这里我用在线解码网站(https://ebtool.com/zh-CN/category-encrypt/)
![alt text](../img-4/image-12.png)
## 解码后发现末尾是%3D(=)结尾,猜测还有base64加密,解密后得到一串数字
![alt text](../img-4/image-13.png)
![alt text](../img-4/image-14.png)
## 猜测是哈希加密,用cmd5解密得到admin
![alt text](../img-4/image-15.png)
## 猜测有管理员admin的路由,这里访问了/enter_network/admin.php,但是显示只有admin的身份才可以
![alt text](../img-4/image-17.png)
## 抓包
![alt text](../img-4/image-18.png)
## 改为`role=admin`,再重放,得到flag另一半,但是不知道是不是完整flag
![alt text](../img-4/image-16.png)