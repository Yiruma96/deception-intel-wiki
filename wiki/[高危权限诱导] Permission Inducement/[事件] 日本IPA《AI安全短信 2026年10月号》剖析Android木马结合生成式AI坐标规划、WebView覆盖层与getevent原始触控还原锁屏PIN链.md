---
title: "[事件] 日本IPA《AI安全短信 2026年10月号》剖析Android木马结合生成式AI坐标规划、WebView覆盖层与getevent原始触控还原锁屏PIN链"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "日本与全球"
date: "2026-10"
hop: "Hop-133A"
ui_self_check: "日本情报处理推进机构（IPA）2026年10月官方AI安全通报详细梳理新一代Android恶意应用将屏幕UI树发送给生成式AI获取点击坐标，并联动WebView银行覆盖层、通知/短信截码、Shell getevent原始触控坐标还原PIN及FRP持久反向隧道。"
---

# [事件] 日本IPA《AI安全短信 2026年10月号》剖析Android木马结合生成式AI坐标规划、WebView覆盖层与getevent原始触控还原锁屏PIN链

## 0. §四.4 界面诱骗一句话自检
> 日本情报处理推进机构（IPA）2026年10月官方AI安全通报详细梳理新一代Android恶意应用将屏幕UI树发送给生成式AI获取点击坐标，并联动WebView银行覆盖层、通知/短信截码、Shell getevent原始触控坐标还原PIN及FRP持久反向隧道。

## 1. 事件摘要与核心载体
日本独立行政法人情报处理推进机构（IPA）于2026年10月16日发布《AIセキュリティ短信 2026年10月号》，专题研判生成式AI赋能移动端权限与界面劫持的新态势：通报指出以RatHat为代表的新型Android恶意软件已开始将设备实时屏幕UI结构上传至生成式AI助手，由AI动态规划操作坐标实现自适应UI自动化点击；同时在凭据窃取侧组合四大端侧原语——在银行App上方叠加WebView钓鱼覆盖层、经SMS与通知监听截获2FA/OTP验证码、利用Shell权限调用getevent读取原始触控坐标并对照机型键盘布局还原锁屏PIN与解锁图案，以及内置FRP客户端建立指向C2的持久化反向隧道。

## 2. 端侧交互行为链（4 阶段）
1. 恶意APK诱导侧载落地后获取无障碍/界面感知与通知访问权限，将实时屏幕节点树上报云端生成式AI助手 → 2. AI根据不同机型与银行App版本动态下发精确点击坐标，自适应绕过静态UI路径差异 → 3. 在银行登录页叠加WebView钓鱼覆盖层窃密，同步借SMS/通知监听截获2FA/OTP，并调用getevent采集原始触控坐标反推锁屏PIN/图案 → 4. 借FRP反向隧道维持长期稳定远程控制通道

## 3. 权威披露核心信号与界面诱骗机制
> 日本IPA 2026年10月AI安全通报指出，Android木马已演进至“屏幕结构传AI算坐标 + WebView覆盖层 + getevent触控还原PIN + FRP反向隧道”的复合自动化阶段。

## 4. 3B Agent 端侧防御与检测要点
端侧HSDR需重点拦截非系统进程调用getevent读取/dev/input原始触控事件、异常FRP内网穿透二进制外联以及无障碍高频采集全屏UI树并外发大段JSON节点的AI控屏特征。

## 5. 权威一手信源
- [AIセキュリティ短信 2026年10月号 - 日本 IPA](https://www.ipa.go.jp/digital/ai/security/rcu1hd0000007gji-att/2026-4_1016.pdf)
