---
title: "[事件] Objective by the Sea v8深入剖析Sploitlight借未签名Spotlight插件动态UTI拦截穿透TCC窃取Photos.sqlite与knowledgeC.db案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2025-10"
hop: "Hop-120B"
ui_self_check: "恶意程序利用macOS对Spotlight插件（.mdimporter）缺乏强制数字签名校验的设计缺口，篡改插件schema与Info.plist拦截动态UTI并调用mdimport，无弹窗绕过TCC窃取Photos.sqlite、knowledgeC.db与iMessage等跨设备iCloud隐私数据。"
---

# [事件] Objective by the Sea v8深入剖析Sploitlight借未签名Spotlight插件动态UTI拦截穿透TCC窃取Photos.sqlite与knowledgeC.db案

## 0. §四.4 界面诱骗一句话自检
> 恶意程序利用macOS对Spotlight插件（.mdimporter）缺乏强制数字签名校验的设计缺口，篡改插件schema与Info.plist拦截动态UTI并调用mdimport，无弹窗绕过TCC窃取Photos.sqlite、knowledgeC.db与iMessage等跨设备iCloud隐私数据。

## 1. 事件摘要与核心载体
Objective by the Sea（OBTS v8）安全会议专题演讲《Sploitlight: Exploiting Spotlight to Bypass TCC on macOS and Leak Private Data from Apple Intelligence》进一步披露利用macOS Spotlight插件体系绕过TCC隐私防护的深层取证细节与检测指标：由于Spotlight .mdimporter插件缺乏严格数字签名强制执行，攻击者可部署未签名或自签名.mdimporter并异常修改其schema与Info.plist以拦截动态UTI（dyn.*），配合调用mdimport（尤其是-i参数）突破TCC对图片库及Apple Intelligence缓存的访问限制，进而接触包含地理位置、人脸人物识别、已删照片、Safari/iMessage聊天、邮件与knowledgeC.db活动轨迹的iCloud同步隐私库。

## 2. 端侧交互行为链（4 阶段）
1. 恶意程序在用户目录落地未签名或自签名.mdimporter Spotlight插件包 → 2. 篡改插件内Info.plist与schema配置以注册对动态UTI（dyn.*）的异常拦截 → 3. 调用系统mdimport工具触发索引器在高权TCC上下文下加载恶意插件，全程零隐私授权弹窗 → 4. 穿透TCC访问受保护的Photos.sqlite、Apple Intelligence缓存及knowledgeC.db并外传跨设备同步隐私

## 3. 权威披露核心信号与界面诱骗机制
> OBTS v8指出macOS未对Spotlight .mdimporter强制数字签名是Sploitlight穿透TCC的根源，检测核心聚焦异常调用mdimport、未签名.mdimporter落地与动态UTI（dyn.*）劫持。

## 4. 3B Agent 端侧防御与检测要点
端侧HSDR应建立三条高置信度检测规则：监控非系统进程异常调用mdimport（尤其含-i/-r参数）、拦截~/Library/Spotlight/新增未签名.mdimporter及审计dyn.*动态UTI异常声明。

## 5. 权威一手信源
- [Sploitlight: Exploiting Spotlight to Bypass TCC on macOS and Leak Private Data from Apple Intelligence - OBTS v8](https://objectivebythesea.org/v8/talks/OBTS_v8_cFossaceca.pdf)
