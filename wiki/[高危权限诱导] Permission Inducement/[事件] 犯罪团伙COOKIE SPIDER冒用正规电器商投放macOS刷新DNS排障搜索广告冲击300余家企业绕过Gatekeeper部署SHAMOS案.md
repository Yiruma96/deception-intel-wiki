---
title: "[事件] 犯罪团伙COOKIE SPIDER冒用正规电器商投放macOS刷新DNS排障搜索广告冲击300余家企业绕过Gatekeeper部署SHAMOS案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "美英日中加墨意等多国（冲击逾300个企业客户环境，刻意避开独联体国家）"
date: "2025-08"
hop: "Hop-106B"
ui_self_check: "企业Mac员工遇到网络小故障在搜索引擎检索“macos flush resolver cache（刷新DNS解析缓存）”等技术排障词时，点击置顶赞助广告（冒充澳洲正规电子产品商店认证主体）进入高仿macOS技术帮助站，按页面给出的一行“官方缓存修复命令”粘贴进终端运行，瞬间绕过Gatekeeper直装SHAMOS窃密器。"
---

# [事件] 犯罪团伙COOKIE SPIDER冒用正规电器商投放macOS刷新DNS排障搜索广告冲击300余家企业绕过Gatekeeper部署SHAMOS案

## 0. §四.4 界面诱骗一句话自检
> 企业Mac员工遇到网络小故障在搜索引擎检索“macos flush resolver cache（刷新DNS解析缓存）”等技术排障词时，点击置顶赞助广告（冒充澳洲正规电子产品商店认证主体）进入高仿macOS技术帮助站，按页面给出的一行“官方缓存修复命令”粘贴进终端运行，瞬间绕过Gatekeeper直装SHAMOS窃密器。

## 1. 事件摘要与核心载体
CrowdStrike威胁情报团队披露成功在超过**300个企业客户环境**中拦截的大规模定向排障恶意广告战役：由电子犯罪组织`COOKIE SPIDER`开发并按MaaS模式出租的`Atomic macOS Stealer`定制变种**`SHAMOS`**（此前曾与`Cuckoo Stealer`共同用于Homebrew恶意广告），在此次行动中放弃容易引起警惕的盗版软件诱饵，转而专门竞价购买Mac运维与办公人员日常高频检索的**macOS系统故障排查词条**（典型如`macos flush resolver cache`）；攻击者盗用澳大利亚一家合法电子产品零售商名称通过Google广告实名展示审核，将美、英、日、中、加、意等多国用户（严格遵守俄语地下论坛行规排除俄罗斯与CIS独联体IP）引流至伪造macOS技术支持文档页，诱导在Terminal执行单行命令绕过Gatekeeper直接拉取运行Mach-O窃密程序。

## 2. 端侧交互行为链（4 阶段）
1. 盗用澳洲合法电子零售商身份投放Google搜索赞助广告，精准劫持`macos flush resolver cache`等Mac日常网络排障关键词 → 2. 服务端执行地理围栏过滤（放行美英日中欧等多国目标，屏蔽CIS独联体地区），渲染高度逼真的macOS命令行排障教程页 → 3. 诱导急于修好网络的办公人员复制页面提供的“单行系统修复命令”粘贴至Terminal执行，直接绕过面向安装包设计的Gatekeeper检查 → 4. 落地运行`COOKIE SPIDER`旗下的`SHAMOS` Mach-O可执行文件，批量搜刮企业浏览器凭据、钥匙串与数字货币资产

## 3. 权威披露原话与界面诱骗信号
> CrowdStrike拦截报告披露，犯罪团伙COOKIE SPIDER冒用合法电子商店投放劫持“macos flush resolver cache”等排障搜索词的恶意广告，在逾300个企业环境中诱导Mac用户执行单行终端命令绕过Gatekeeper直接部署SHAMOS窃密木马。

## 4. 3B Agent 端侧防御与检测要点
针对最具迷惑性的“IT技术排障文档型命令诱导”，端侧page-tagger须重点识别搜索广告跳转落地页中将简单系统命令（如`dscacheutil -flushcache`）偷梁换柱拼接`base64`/`curl`远程下载执行的欺诈代码块，并由HSDR阻断终端Shell从非软件源拉取无签名Mach-O。

## 5. 权威一手信源
- [Falcon Platform Prevents COOKIE SPIDER's SHAMOS Delivery via Fake 'macOS Flush Resolver Cache' Help Ads Across 300+ Environments - CrowdStrike](https://www.crowdstrike.com/en-us/blog/falcon-prevents-cookie-spider-shamos-delivery-macos/)
