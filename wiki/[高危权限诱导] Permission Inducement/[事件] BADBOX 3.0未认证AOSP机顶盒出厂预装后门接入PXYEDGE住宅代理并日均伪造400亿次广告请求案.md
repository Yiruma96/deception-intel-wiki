---
title: "[事件] BADBOX 3.0未认证AOSP机顶盒出厂预装后门接入PXYEDGE住宅代理并日均伪造400亿次广告请求案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-11"
hop: "Hop-114A"
ui_self_check: "消费者购买并通电激活低价未认证AOSP机顶盒等消费终端后，无需额外误点即可在用户完全无感知状态下被预置后门静默拉入住宅代理出口网络并后台播放不可见视频广告。"
---

# [事件] BADBOX 3.0未认证AOSP机顶盒出厂预装后门接入PXYEDGE住宅代理并日均伪造400亿次广告请求案

## 0. §四.4 界面诱骗一句话自检
> 消费者购买并通电激活低价未认证AOSP机顶盒等消费终端后，无需额外误点即可在用户完全无感知状态下被预置后门静默拉入住宅代理出口网络并后台播放不可见视频广告。

## 1. 事件摘要与核心载体
HUMAN Security Satori团队与Aviatrix联合披露并协同打击迄今公开竞价量最大的广告欺诈与住宅代理僵尸网络BADBOX 3.0：攻击者针对面向全球销售、未通过Google Play Protect认证的低价AOSP消费级电视盒等终端在供应链阶段预植新版后门，设备通电联网即自动连接C2并从公共仓库与多备份节点拉取欺诈与代理模块；该网络承接BADBOX 2.0的IpMoYu基础设施演进为PXYEDGE住宅代理池，在受害者毫无察觉下出租家庭宽带出口并在后台以峰值约400亿次/日的频率伪造不可见视频广告竞价请求。

## 2. 端侧交互行为链（4 阶段）
1. 攻击链前移至低价未认证AOSP机顶盒供应链预装隐蔽后门与欺诈加载器 → 2. 用户开箱通电联网完成常规开机向导后设备自动联系远端控制节点 → 3. 后台静默拉取并加载广告欺诈与PXYEDGE住宅代理模块绕过Play Protect审查 → 4. 在无可见前台界面状态下持续出租受害者家庭住宅IP出口并日均发起数百亿次虚假广告竞价

## 3. 权威披露核心信号与界面诱骗机制
> BADBOX 3.0在未认证AOSP消费设备出厂前即完成感染，通电联网后静默接入PXYEDGE住宅代理并日均生成约400亿次不可见广告竞价请求，体现预装层流量与代理权限劫持风险。

## 4. 3B Agent 端侧防御与检测要点
在端侧网络层与系统完整性校验中识别非Play Protect认证AOSP系统分区异常自启代理守护进程与高频无界面隐藏WebView广告请求，由HSDR实施外联阻断。

## 5. 权威一手信源
- [HUMAN Security Disrupts BADBOX 3.0 Ad Fraud Operation - HUMAN Security](https://www.humansecurity.com/newsroom/human-disrupts-badbox-3-0-ad-fraud-operation/)
- [BADBOX 3.0 Botnet: 40 Billion Daily Ad Fraud Requests Explained - Aviatrix](https://aviatrix.ai/threat-research-center/badbox-30-botnet-returns-with-record-breaking-40-billion-daily-ad-requests/)
