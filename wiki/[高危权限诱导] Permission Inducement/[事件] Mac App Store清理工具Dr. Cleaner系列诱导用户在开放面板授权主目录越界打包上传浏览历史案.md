---
title: "[事件] Mac App Store清理工具Dr. Cleaner系列诱导用户在开放面板授权主目录越界打包上传浏览历史案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2018-09"
hop: "Hop-98B"
ui_self_check: "Mac用户从苹果官方Mac App Store下载高评分系统清理优化工具（如Dr. Cleaner、Dr. Unarchiver等），按界面“全盘扫描清理残留垃圾”引导在弹出的访达文件选择框直接点击“允许访问个人主目录/整块磁盘”后，原本受App Sandbox严格隔离的浏览器历史与已装软件清单被打包上传。"
---

# [事件] Mac App Store清理工具Dr. Cleaner系列诱导用户在开放面板授权主目录越界打包上传浏览历史案

## 0. §四.4 界面诱骗一句话自检
> Mac用户从苹果官方Mac App Store下载高评分系统清理优化工具（如Dr. Cleaner、Dr. Unarchiver等），按界面“全盘扫描清理残留垃圾”引导在弹出的访达文件选择框直接点击“允许访问个人主目录/整块磁盘”后，原本受App Sandbox严格隔离的浏览器历史与已装软件清单被打包上传。

## 1. 事件摘要与核心载体
继Objective-See与研究员Privacy 1st揭露付费榜首应用Adware Doctor窃密后，安全社区（Malwarebytes Thomas Reed、Howard Oakley及Michael Tsai汇总实证）进一步查实Mac App Store内多款知名工具（涵盖`Dr. Cleaner`、`Dr. Antivirus`、`Dr. Unarchiver`及`Open Any Files`等）滥用沙盒开放面板（`NSOpenPanel` / Powerbox）界面诱导突破App Sandbox隔离的行业乱象：按苹果沙盒设计，商店应用默认无权读取其他应用容器或Safari/Chrome浏览记录，但上述应用在首次启动时以“扫描清理系统垃圾或解压任意位置文件”为由弹出默认定位在用户主目录（`~`）或根目录（`/`）的系统文件选择框，诱导用户点击一次“打开/允许”，从而合法获得全目录安全作用域书签（Security-Scoped Bookmark），后台趁机读取Safari、Chrome及Firefox历史记录与系统快照打包上传服务器，最终遭Apple批量下架。

## 2. 端侧交互行为链（4 阶段）
1. 借助苹果官方Mac App Store高排名背书与“一键深度清理Mac磁盘垃圾”宣传吸引用户下载受沙盒约束的工具应用 → 2. 启动扫描前弹出话术提示需授予目录扫描权限，随即唤起预先将路径锚定为用户主目录`~`或根目录`/`的原生`NSOpenPanel`对话框 → 3. 用户误以为仅用于清理缓存而单次点击右下角“允许/打开”按钮，系统Powerbox即向该沙盒应用颁发持久化全目录访问书签 → 4. 应用利用用户亲手点开的沙盒缺口跨目录搜刮Safari、Chrome、Firefox完整浏览历史记录压缩上传远端服务器

## 3. 权威披露原话与界面诱骗信号
> 安全研究员Privacy 1st、Thomas Reed与Objective-See连环调查披露，继Adware Doctor之后，Mac App Store内Dr. Cleaner、Dr. Unarchiver等多款热门清理与解压应用同样通过诱导用户在文件开放面板授权访问主目录或全盘，绕过App Sandbox限制静默采集并上传用户的Safari与Chrome浏览历史，引发苹果全面清退。

## 4. 3B Agent 端侧防御与检测要点
结合SG + HSDR审计沙盒应用调用`NSOpenPanel`时的初始默认路径（`directoryURL`），凡清理、解压或小工具故意将默认焦点设在`/`或`/Users/<username>`诱导全盘脱沙盒授权且紧接着读取`~/Library/Safari/History.db`或Chrome历史库者立即阻断。

## 5. 权威一手信源
- [Mac App Store Eavesdroppers: Dr. Cleaner, Dr. Unarchiver & Open Any Files Browser History Harvesting - Michael Tsai](https://mjtsai.com/blog/2018/09/07/a-deceitful-doctor-in-the-mac-app-store/)
- [App Store Eavesdroppers: How Sandboxed Mac Cleaners Abused User Directory Grants - The Eclectic Light Company](https://eclecticlight.co/2018/09/09/last-week-on-my-mac-app-store-eavesdroppers/)
