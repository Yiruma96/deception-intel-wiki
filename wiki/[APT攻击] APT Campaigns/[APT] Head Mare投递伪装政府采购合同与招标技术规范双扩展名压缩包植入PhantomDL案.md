---
title: "[APT] Head Mare投递伪装政府采购合同与招标技术规范双扩展名压缩包植入PhantomDL案"
schema_version: "2.3"
entry_type: "APT"
category: "[APT攻击] APT Campaigns"
region: "俄罗斯 / 白俄罗斯"
date: "2024-09"
hop: "Hop-72B"
ui_self_check: "俄罗斯与白俄罗斯政企员工在归档软件窗口查看采购合同、发票或开发技术规范书时，被同名掩护文档与双扩展名伪装图标欺骗而双击打开，直接触发PhantomDL后门执行。"
---

# [APT] Head Mare投递伪装政府采购合同与招标技术规范双扩展名压缩包植入PhantomDL案

## 0. §四.4 界面诱骗一句话自检
> 俄罗斯与白俄罗斯政企员工在归档软件窗口查看采购合同、发票或开发技术规范书时，被同名掩护文档与双扩展名伪装图标欺骗而双击打开，直接触发PhantomDL后门执行。

## 1. 事件摘要与核心载体
卡巴斯基披露Head Mare组织针对俄白政企发送冠以政府采购合同、发票或技术规范书名称的特制压缩包，利用空白字符填充与双扩展名伪装成办公文档，诱导员工在归档窗口双击查阅时植入Go与Python编写的PhantomDL后门。

## 2. 端侧交互行为链（4 阶段）
1. 发送伪装政府采购合同协议或项目招标规范书的定向鱼叉邮件 → 2. 员工在压缩包预览界面看到正常商务公文标题并双击打开 → 3. 归档漏洞或双扩展名伪装机制触发执行同目录恶意载荷 → 4. 植入PhantomDL与PhantomCore后门搜刮内网文件并部署勒索软件

## 3. 权威披露原话与界面诱骗信号
> samples of PhantomDL and PhantomCore were named to resemble business documents and had double extensions.

## 4. 3B Agent 端侧防御与检测要点
及时更新WinRAR等归档软件修补同名目录执行漏洞，端侧智能体在归档预览与解压环节阻断带大量空白填充与文档双扩展名的可执行文件。

## 5. 权威一手信源
- [Head Mare hacktivists: attacks on companies in Russia and Belarus | Kaspersky Securelist](https://securelist.com/head-mare-hacktivists/113555/)
