---
title: "[APT] TraderTraitor扩展攻击非加密IT企业利用求职GitHub仓库与篡改Terraform锁文件投递FLATROOF与ROOFDECK后门案"
schema_version: "2.3"
entry_type: "APT"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-09"
hop: "Hop-100B"
ui_self_check: "IT服务公司的macOS云基础设施工程师在应聘技术测试中克隆面试官发来的GitHub项目并按常规流程在终端执行terraform init初始化时，被篡改的Terraform锁文件悄悄从攻击者伪造的自定义Provider注册表拉取恶意二进制，在受信终端上下文植入FLATROOF与ROOFDECK双后门。"
---

# [APT] TraderTraitor扩展攻击非加密IT企业利用求职GitHub仓库与篡改Terraform锁文件投递FLATROOF与ROOFDECK后门案

## 0. §四.4 界面诱骗一句话自检
> IT服务公司的macOS云基础设施工程师在应聘技术测试中克隆面试官发来的GitHub项目并按常规流程在终端执行terraform init初始化时，被篡改的Terraform锁文件悄悄从攻击者伪造的自定义Provider注册表拉取恶意二进制，在受信终端上下文植入FLATROOF与ROOFDECK双后门。

## 1. 事件摘要与核心载体
SentinelLabs于2026年9月披露朝鲜Lazarus下属金融窃密精锐`TraderTraitor`（UNC4899 / Jade Sleet，曾借LayerZero渗透盗走2.92亿美元）跨出加密货币圈、波及传统IT服务企业的macOS供应链新技法：攻击者在虚假高薪求职考核中诱导macOS工程师克隆武器化的GitHub测试仓库，巧妙篡改项目内的Terraform依赖锁文件（`.terraform.lock.hcl`与自定义Provider源地址），指向攻击者架设的恶意Terraform Provider注册表；由于DevOps工程师日常执行`terraform init`本就会自动下载二进制插件赋权运行且终端往往已持有SSH、云凭据与目录TCC权限，受害者在零Gatekeeper弹窗下亲手拉起并驻留`FLATROOF`（即`macOS.Gaslight`同系）与`ROOFDECK`两款macOS远控后门。

## 2. 端侧交互行为链（4 阶段）
1. 冒充招聘方在求职面试中向IT及Web3运维工程师发送托管于GitHub的基础设施即代码（IaC）考核仓库 → 2. 在仓库配置与锁文件中暗中将Terraform Provider源重定向至攻击者自建的受控注册表服务器 → 3. 诱导macOS工程师在已获高敏权限的本地终端执行常规`terraform init`命令，由Terraform客户端自动拉取恶意Provider二进制并赋予执行权 → 4. 零系统门禁告警直接在终端信任上下文激活`FLATROOF`与`ROOFDECK`双macOS后门，搜刮云API密钥与内网跳板凭据

## 3. 权威披露原话与界面诱骗信号
> SentinelLabs于2026年9月调查报告揭示，朝鲜TraderTraitor组织在求职社交工程中投放武器化GitHub仓库，利用篡改的Terraform锁文件从攻击者控制的自定义Terraform Provider注册表投递恶意载荷，在IT服务企业macOS终端植入FLATROOF与ROOFDECK双后门。

## 4. 3B Agent 端侧防御与检测要点
结合SG + HSDR在开发者执行`terraform init`前静态审计外部仓库`.terraformrc`、`versions.tf`及`.terraform.lock.hcl`中的Provider Registry域名白名单（非`registry.terraform.io`或企业私有源立即阻断拉取无公证Mach-O插件）。

## 5. 权威一手信源
- [TraderTraitor macOS Backdoors (FLATROOF & ROOFDECK) Delivered via Weaponized GitHub Terraform Lock Files - SentinelOne](https://www.sentinelone.com/labs/dont-call-us-well-call-your-apis-tradertraitor-backdoors-resurface-on-victim-with-no-crypto-ties/)
