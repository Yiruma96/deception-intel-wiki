---
title: "[事件] Android AutofillService自动填充服务权限边界（2026-12更新）：BIND_AUTOFILL_SERVICE跨应用遍历AssistStructure与onSaveRequest收割凭据"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-12"
hop: "Hop-147A"
ui_self_check: "2026年12月更新的Android自动填充框架与服务构建文档明确声明BIND_AUTOFILL_SERVICE的应用获启用后可借AssistStructure遍历其他应用的ViewNode并通过onSaveRequest()持久化账号密码与银行卡号，构成绕过无障碍服务的高隐蔽凭据收割诱导面。"
---

# [事件] Android AutofillService自动填充服务权限边界（2026-12更新）：BIND_AUTOFILL_SERVICE跨应用遍历AssistStructure与onSaveRequest收割凭据

## 0. §四.4 界面诱骗一句话自检
> 2026年12月更新的Android自动填充框架与服务构建文档明确声明BIND_AUTOFILL_SERVICE的应用获启用后可借AssistStructure遍历其他应用的ViewNode并通过onSaveRequest()持久化账号密码与银行卡号，构成绕过无障碍服务的高隐蔽凭据收割诱导面。

## 1. 事件摘要与核心载体
综合Android Developers官方《Build autofill services》与《Autofill framework》（2026年12月4日更新）：Android 8.0+开放第三方应用声明BIND_AUTOFILL_SERVICE注册为系统级自动填充服务；一旦用户在系统设置中将其设为当前自动填充提供方，该服务即可在用户操作网银、邮箱、浏览器及其他App时接收AssistStructure完整视图树（遍历ViewNode节点）、支持短信OTP自动填充，并借SaveInfo与onSaveRequest()在表单提交瞬间提示保存并获取用户键入的明文用户名、密码与信用卡信息。相比强警告的无障碍服务，黑产伪装“一键填表/免费密码管家”诱导切换自动填充服务的隐蔽性更高。

## 2. 端侧交互行为链（4 阶段）
1. 恶意或灰产工具App伪装为“智能表单助手/安全密码本”，弹出内置引导窗诱导用户点击跳转系统自动填充设置页 → 2. 受害者将其勾选为默认AutofillService提供方，系统随即在用户打开网银、钱包与浏览器登录页时向该服务派发AssistStructure视图树 → 3. 恶意服务通过返回SaveInfo触发“保存密码”提示或直接监听ViewNode文本与SMS OTP填充事件，经onSaveRequest()静默收割全机跨应用登录凭据 → 4. 端侧SG与HSDR需严审非知名密码管理器申请BIND_AUTOFILL_SERVICE并监控低信誉应用引导切换系统自动填充服务的行为

## 3. 权威披露核心信号与界面诱骗机制
> Android AutofillService允许获启用的第三方服务跨应用遍历AssistStructure视图节点并通过onSaveRequest持久化表单凭据，成为替代无障碍窃密的隐蔽诱导入口。

## 4. 3B Agent 端侧防御与检测要点
端侧SG应高危标记非主流密码管理器声明BIND_AUTOFILL_SERVICE；HSDR需拦截侧载或低信誉App引导用户进入“系统 > 语言和输入法 > 自动填充服务”切换默认提供方的行为。

## 5. 权威一手信源
- [Build autofill services | Identity - Android Developers](https://developer.android.com/identity/autofill/autofill-services)
- [Autofill framework | Identity - Android Developers](https://developer.android.com/identity/autofill)
