---
title: "[APT] VajraSpy伪装巴基斯坦新闻资讯与私密聊天应用诱导授权无障碍窃取通讯隐私案"
schema_version: "2.3"
entry_type: "APT"
category: "[高危权限诱导] Permission Inducement"
region: "巴基斯坦 / 印度"
date: "2024-02"
hop: "Hop-71B"
ui_self_check: "受害者在伪装成乌尔都语新闻客户端或Wave Chat私密聊天软件的注册与启动引导界面，被网恋交友话术及创建账号需验证手机号并开启无障碍与通知权限的提示诱导授权，导致加密聊天记录、通话录音与文档被实时窃取。"
---

# [APT] VajraSpy伪装巴基斯坦新闻资讯与私密聊天应用诱导授权无障碍窃取通讯隐私案

## 0. §四.4 界面诱骗一句话自检
> 受害者在伪装成乌尔都语新闻客户端或Wave Chat私密聊天软件的注册与启动引导界面，被网恋交友话术及创建账号需验证手机号并开启无障碍与通知权限的提示诱导授权，导致加密聊天记录、通话录音与文档被实时窃取。

## 1. 事件摘要与核心载体
ESET披露摩诃草（Patchwork）组织以社交美人计诱骗南亚目标从Google Play或外链下载Rafaqat新闻与Wave Chat等12款伪装应用，弹窗诱导开启无障碍服务后在后台代用户自动放行全部高危权限，抓取WhatsApp与Signal屏幕消息及通话录音。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者通过社交平台网恋话术诱导目标下载伪装私密聊天或本地新闻应用 → 2. 展示预设巴基斯坦区号注册页诱导填号并弹窗索取无障碍与通知读取权限 → 3. 开启无障碍后后台自动点击允许通讯录、短信、麦克风及相机全部权限 → 4. 实时抓取屏幕加密聊天文本、拦截通知验证码并录制环境音回传

## 3. 权威披露原话与界面诱骗信号
> It also behaves differently upon initial launch, asking the user to allow accessibility services. Once allowed, these services automatically enable all the necessary permissions on the user's behalf

## 4. 3B Agent 端侧防御与检测要点
切勿轻信陌生社交账号推荐安装小众聊天软件，端侧安全智能体需严厉阻断利用无障碍服务自动点击系统权限审批弹窗的自提权链路。

## 5. 权威一手信源
- [VajraSpy: A Patchwork of espionage apps | ESET Research](https://www.eset.com/blog/en/research/vajraspy-patchwork-espionage-apps/)
