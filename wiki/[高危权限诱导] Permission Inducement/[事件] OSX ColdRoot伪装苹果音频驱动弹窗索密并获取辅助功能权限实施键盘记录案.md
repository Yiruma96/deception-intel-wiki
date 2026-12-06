---
title: "[事件] OSX ColdRoot伪装苹果音频驱动弹窗索密并获取辅助功能权限实施键盘记录案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2018-02"
hop: "Hop-82A"
ui_self_check: "受害者在伪装苹果音频驱动调用的macOS标准身份认证弹窗与隐私辅助功能授权界面，被加载系统音频组件需管理员验证的假象欺骗，诱导输入用户凭据并开启辅助功能全局监听权限。"
---

# [事件] OSX ColdRoot伪装苹果音频驱动弹窗索密并获取辅助功能权限实施键盘记录案

## 0. §四.4 界面诱骗一句话自检
> 受害者在伪装苹果音频驱动调用的macOS标准身份认证弹窗与隐私辅助功能授权界面，被加载系统音频组件需管理员验证的假象欺骗，诱导输入用户凭据并开启辅助功能全局监听权限。

## 1. 事件摘要与核心载体
跨平台远控ColdRoot伪装采用文稿系统图标的苹果音频驱动程序，调用系统特权接口弹出原生认证框骗取密码，注册守护进程并开启辅助功能记录按键。

## 2. 端侧交互行为链（4 阶段）
1. 使用标准文稿系统图标与苹果音频驱动名称诱骗用户双击启动 → 2. 调用系统特权授权接口弹出原生认证对话框骗取用户管理员凭据 → 3. 以最高权限写入系统级启动守护进程并尝试注入或获取辅助功能授权 → 4. 创建底层图形事件监听钩子实时记录全局按键并开启远程桌面控制

## 3. 权威披露原话与界面诱骗信号
> When executed, the application displays a standard authentication prompt, requesting user credentials. After the user enters their creds, then application performs no other readily visible action.

## 4. 3B Agent 端侧防御与检测要点
检测无苹果官方签名却冠以系统音频驱动名称的程序调用特权跳板进程及创建全局按键事件监听行为。

## 5. 权威一手信源
- [Tearing Apart the Undetected (OSX)Coldroot RAT - Objective-See](https://objective-see.org/blog/blog_0x2A.html)
