---
title: "[事件] WireLurker木马化四百六十七款第三方商店Mac应用驻留监听USB并诱导iPhone点击信任企业描述文件案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "中国与全球苹果生态"
date: "2014-11"
hop: "Hop-94B"
ui_self_check: "Mac用户从第三方软件门户下载安装CleanApp等四百余款破解Mac软件正常使用时，一旦用USB数据线插入未越狱iPhone充电，手机桌面即自动多出重打包应用并在点击时弹出信任第三方企业级开发者确认框。"
---

# [事件] WireLurker木马化四百六十七款第三方商店Mac应用驻留监听USB并诱导iPhone点击信任企业描述文件案

## 0. §四.4 界面诱骗一句话自检
> Mac用户从第三方软件门户下载安装CleanApp等四百余款破解Mac软件正常使用时，一旦用USB数据线插入未越狱iPhone充电，手机桌面即自动多出重打包应用并在点击时弹出信任第三方企业级开发者确认框。

## 1. 事件摘要与核心载体
Palo Alto Networks Unit 42揭露里程碑式跨Mac与iOS双端感染战役WireLurker：攻击者将恶意加载器与脚本重打包进第三方Mac应用商店“麦芽地”上的467款OS X软件（累计下载超35.6万次）；受害者在Mac上安装运行表面正常的软件后，后台隐藏守护进程利用libimobiledevice持续监听USB接口——一旦接入未越狱iPhone或iPad，立即利用滥用的企业级分发证书（Enterprise Provisioning）跨端静默安装篡改版iOS应用，并在用户首次点击图标时诱导确认“信任第三方企业级应用”弹窗完成非越狱接管。

## 2. 端侧交互行为链（4 阶段）
1. 将三层隐藏载荷批量捆绑进第三方Mac商店467款热门破解应用中诱导三十余万次下载运行 → 2. 前台启动正常Mac软件掩人耳目，后台注册多个守护进程调用libimobiledevice持续监控USB端口 → 3. 检测到未越狱iOS设备通过USB连接Mac时，利用企业级证书签名机制自动向手机侧载重打包恶意应用 → 4. 诱导手机机主首次点开应用时在iOS系统弹窗点击继续信任该企业配置描述文件，窃取通讯录与iMessage

## 3. 权威披露原话与界面诱骗信号
> Unit 42白皮书披露，WireLurker重打包麦芽地商店467款OS X应用获超35万次下载，驻留Mac后台通过USB监测接入的未越狱iOS设备，利用企业级分发描述文件与首次打开确认弹窗跨端植入间谍载荷。

## 4. 3B Agent 端侧防御与检测要点
在macOS端由SG + HSDR拦截非官方同步工具后台常驻调用libimobiledevice监听USB连接静默向移动终端推送IPA，并在iOS端严控非本单位Enterprise Provisioning企业证书信任授权。

## 5. 权威一手信源
- [WireLurker: A New Era in OS X and iOS Malware via 467 Trojanized Mac Apps & Enterprise Provisioning - Unit 42](https://unit42.paloaltonetworks.com/wirelurker-new-era-os-x-ios-malware/)
- [Unit 42 Technical Whitepaper: WireLurker Mac Bundle Repackaging and iOS Enterprise Profile Dialog](https://cdn.geektime.co.il/wp-content/uploads/2014/11/unit42-wirelurker.pdf)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] macOS_WireLurker_USB_iOSTrojanizer_5d4f4fb2|[sample] macOS_WireLurker_USB_iOSTrojanizer_5d4f4fb2（Unit 42里程碑跨端木马WireLurker：驻留Mac监控USB连接并向越狱/非越狱iPhone植入企业签名木马）]]（`sha256:5d4f4fb2a663` · 本地实样已落盘）
