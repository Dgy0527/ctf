# 题目
```
前景需要：小苕在省护值守中，在灵机一动情况下把设备停掉了，甲方问：为什么要停设备？小苕说：我第六感告诉我，这机器可能被黑了。
这是他的服务器，请你找出以下内容作为通关条件：
1.攻击者的两个IP地址
2.隐藏用户名称
3.黑客遗留下的flag【3个】

用户：administrator
密码：xj@123456
```



# 账号密码 :administrator、xj@123456

# 攻击者隐藏用户名称 :hack6618$
# 攻击者的两个ip :192.168.75.130、192.168.75.129
# 三个攻击者留下的flag : 、flag{888666abc}l、

# 1、攻击者的两个IP地址
# 两个IP都在Apache日志目录logs里,刚开始可能要用记事本打开才能看得见
## `D:\phpstudy_pro\Extensions\Apache2.4.39\logs\access.log.1710201600`
![alt text](../img-3/image-51.png)
# 也可以用Linux命令统计ip出现的频率
## `awk '{print $1} access.log.1710201600 | sort | uniq -c | sort`
![alt text](../img-3/image-63.png)



# 2、攻击者隐藏用户名称
# 在cmd里看不到隐藏用户,要到powershell里查看
## `net user`
![alt text](../img-3/image-52.png)
# 在powershell里可以看到隐藏用户为hack6618$
## `Get-LocalUser`
![alt text](../img-3/image-53.png)
# 也可以`win+R` -> `lusrmgr.msc`(本地用户和组)
![alt text](../img-3/image-65.png)

# 三个攻击者留下的flag
# (1)flag1(flag{zgsfsys@sec})
## `win+R`(搜索run/运行),输入`taskschd.msc`打开任务计划程序,找和flag相关的,找到了一个`Attack@Flag`,发现flag
![alt text](../img-3/image-55.png)
# (2)flag2(flag{888666abc})
## 接着上面的操作,点击操作可以看到还有一个启动程序system.bat
![alt text](../img-3/image-64.png)
## `C:\Users\hack6618$\Downloads\system.bat` :右键点击编辑flag
![alt text](../img-3/image-54.png)
## 因为是管理员权限也可以修改hack6618$的密码后登录hack用户,看到system.bat文件,右键点击编辑得到flag
### `net user hack6618$ qq@123456`
![alt text](../img-3/image-57.png)
![alt text](../img-3/image-56.png)
# (3)flag3(flag{H@Ck@sec})
## 启动phpstudy访问站点但是没有密码,用Z-Blog官方的密码重置工具`nologin.php`(登录管理员成功后要把这个php文件删掉,不然相当于在本机留了个后门,我这里登录成功后它自己删除了)
```
下载网址(https://update.zblogcn.com/tools/nologin.zip)
使用说明(https://bbs.zblogcn.com/thread-83419.html)
```
## nologin.php要和zb_system在同一级目录下
![alt text](../img-3/image-58.png)
## 访问/nologin.php,看到有一个Hacker管理员账户,点击登录
![alt text](../img-3/image-59.png)
## 点击头像后可以看到flag
![alt text](../img-3/image-60.png)

# 因为提交到第三个flag时它会直接退出不会显示是否提交成功,所以这里将两个flag的提交顺序打乱可以看到都提交成功
![alt text](../img-3/image-61.png)
![alt text](../img-3/image-62.png)



# D盾(https://www.d99net.net/)