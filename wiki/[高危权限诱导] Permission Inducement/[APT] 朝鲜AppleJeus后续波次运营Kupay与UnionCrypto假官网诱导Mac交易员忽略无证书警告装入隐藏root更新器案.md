---
title: "[APT] 朝鲜AppleJeus后续波次运营Kupay与UnionCrypto假官网诱导Mac交易员忽略无证书警告装入隐藏root更新器案"
schema_version: "2.3"
entry_type: "APT"
category: "[高危权限诱导] Permission Inducement"
region: "全球加密货币机构与交易员"
date: "2021-04"
hop: "Hop-94B"
ui_self_check: "加密货币从业者访问界面专业的UnionCryptoTrader、Kupay Wallet或CoinGoTrade官网下载macOS版DMG安装器，按客服或页面指引手动放行无数字证书警告并输入安装密码后，点开头隐藏守护进程即以root权限常驻。"
---

# [APT] 朝鲜AppleJeus后续波次运营Kupay与UnionCrypto假官网诱导Mac交易员忽略无证书警告装入隐藏root更新器案

## 0. §四.4 界面诱骗一句话自检
> 加密货币从业者访问界面专业的UnionCryptoTrader、Kupay Wallet或CoinGoTrade官网下载macOS版DMG安装器，按客服或页面指引手动放行无数字证书警告并输入安装密码后，点开头隐藏守护进程即以root权限常驻。

## 1. 事件摘要与核心载体
美国CISA与FBI联合技术通报（AA21-048A）拆解朝鲜Lazarus组织AppleJeus行动七大迭代版本中的无签名社工分支：除早期借Sectigo证书签名的Celas Trade Pro外，后续UnionCryptoTrader、Kupay Wallet与CoinGoTrade等多个虚假加密交易平台直接分发无数字证书的macOS DMG安装器；攻击者依靠高度逼真的公司官网与社交工程说服受害者忽略macOS安装前弹出的未签名安全警告完成安装，利用postinstall脚本将带前导点隐藏的`.vip.unioncrypto.plist`与`.unioncryptoupdater`以root权限移入LaunchDaemons长期潜伏。

## 2. 端侧交互行为链（4 阶段）
1. 搭建Kupay Wallet、UnionCrypto与CoinGoTrade等全套虚假加密软件公司网站及社媒定向引流 → 2. 向macOS目标下发无数字签名证书的DMG安装器，通过社工信任诱导用户忽略系统未验证警告继续安装 → 3. 安装向导获取管理员权限执行postinstall脚本，释放以点号开头在访达与ls中默认隐藏的更新器二进制 → 4. 将隐藏plist属主设为root移入/Library/LaunchDaemons，伪装自动更新服务采集主机指纹下发远控载荷

## 3. 权威披露原话与界面诱骗信号
> CISA联合安全通报（AA21-048A）披露，AppleJeus在UnionCryptoTrader、Kupay Wallet与CoinGoTrade战役中使用无证书macOS DMG安装器诱导用户越过安装前安全警告，由postinstall脚本将点号隐藏的更新程序设为root级LaunchDaemon驻留。

## 4. 3B Agent 端侧防御与检测要点
结合SG + HSDR对未签名加密货币客户端DMG/PKG的postinstall脚本实施沙箱预审，严厉拦截向`/Library/LaunchDaemons`写入以`.`开头的隐藏plist与二进制文件的持久化行为。

## 5. 权威一手信源
- [CISA Joint Cybersecurity Advisory AA21-048A: AppleJeus macOS DMG Installers & Hidden LaunchDaemons](https://www.cisa.gov/news-events/cybersecurity-advisories/aa21-048a)
