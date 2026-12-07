---
title: "[事件] Apple Platform Security《Credential provider extensions》：第三方密码自动填充扩展授权路径与假密码管家扩展诱导风险"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2021-02"
hop: "Hop-144B"
ui_self_check: "Apple官方凭据提供程序扩展规范阐明macOS用户可在“系统设置 > 扩展”将第三方App指定为Password AutoFill凭据提供方，揭示冒牌密码管理器或效率插件诱导开启凭据扩展后钓鱼收割凭据的潜在风险面。"
---

# [事件] Apple Platform Security《Credential provider extensions》：第三方密码自动填充扩展授权路径与假密码管家扩展诱导风险

## 0. §四.4 界面诱骗一句话自检
> Apple官方凭据提供程序扩展规范阐明macOS用户可在“系统设置 > 扩展”将第三方App指定为Password AutoFill凭据提供方，揭示冒牌密码管理器或效率插件诱导开启凭据扩展后钓鱼收割凭据的潜在风险面。

## 1. 事件摘要与核心载体
Apple官方《Credential provider extensions》说明了macOS（系统设置 > 扩展）与iOS允许用户将第三方应用注册为系统级Password AutoFill凭据提供程序扩展的架构：该扩展需提供凭据选择视图，并可将站点与用户名元数据注册至系统自动补全建议栏（密码本身仅在用户点选填充时向扩展通信获取），元数据随应用容器隔离并在卸载时清除。尽管该机制隔离了系统默认钥匙串，但若黑产伪装为“免费全能密码管家/一键填表助手”诱导用户在系统设置勾选启用其凭据提供扩展，并进一步诱骗用户将原有密码导入或在其扩展视图中输入主密码，即可形成高隐蔽性的凭据收割入口。

## 2. 端侧交互行为链（4 阶段）
1. 伪装为“免费加密密码箱/表单自动填充工具”的恶意或灰产macOS App引导用户打开“系统设置 > 扩展”开启其Credential Provider Extension → 2. 启用后该扩展获得介入Safari与App登录框自动补全建议列表的入口展示权 → 3. 恶意扩展进一步在自定义凭据选择视图中诱骗用户导入浏览器密码CSV或输入主密码与高频站点登录凭据 → 4. 端侧防线需对无知名开发商背书的新装App引导开启系统级凭据提供程序扩展及请求导入浏览器密码库的行为实施强预警

## 3. 权威披露核心信号与界面诱骗机制
> macOS允许用户在系统设置将第三方应用设为凭据提供程序扩展介入自动填充视图，须警惕山寨密码管家诱导开启并诱骗导入凭据。

## 4. 3B Agent 端侧防御与检测要点
端侧HSDR应审计系统新增的第三方Credential Provider Extension签名信誉，并对低信誉应用引导用户导出/导入Safari或Chrome密码文件的流程触发高危提醒。

## 5. 权威一手信源
- [Credential provider extensions - Apple Support](https://support.apple.com/guide/security/credential-provider-extensions-sec6319ac7b9/web)
