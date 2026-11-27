# 题目
```
挑战内容-Web1
前景需要：
小李在值守的过程中，发现有CPU占用飙升，出于胆子小，就立刻将服务器关机，并找来正在吃苕皮的hxd帮他分析，这是他的服务器系统，请你找出以下内容，并作为通关条件：

1.攻击者的shell密码

2.攻击者的IP地址

3.攻击者的隐藏账户名称

4.攻击者挖矿程序的矿池域名(仅域名)

5.有实力的可以尝试着修复漏洞

相关账户密码
用户:administrator

密码:Zgsf@admin.com
```

# 攻击者的shell密码
# 攻击者的IP地址 :192.168.126.1
# 攻击者的隐藏账户名称 :hack168$
# 木马文件 :C:\phpstudy_pro\WWW\content\plugins\tips\icon_tips.gif
# 挖矿程序 :C:\Users\Administrator\Desktop\kuang.exe



# wmic(Windows Management Instrumentation Command-line) :Windows管理规范命令行工具 

## `wmic useraccount get name,fullname,disabled` :查询系统中所有用户账户的用户名、全名以及是否被禁用的状态
## 与`net user`的区别 :`net user`默认不显示以`$`结尾的隐藏账户

## Powershell :`Get-LocalUser`、`Get-LocalUser | Select-Object Name, FullName, Enabled`



# kuang.exe
# `python.exe -m pip install --upgrade pip` :先更新python
# `pip install pyinstxtractor-ng` :安装pyinstxtractor-ng将exe解包
# `pyinstxtractor-ng Kuang.exe` :解包PyInstaller打包的Python程序,提取出pyc文件