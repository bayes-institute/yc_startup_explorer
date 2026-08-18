# Getting Started - KubeSail Docs

**URL:** https://docs.kubesail.com/getting-started/

---

## Getting Started#

This guide will step you through the process of self-hosting an app. We’ll use Photostructure as our example app. At the end of the guide, you’ll have a server you own up and running on which you can install apps, host websites, and backup your data. You can use our free-tier and bring your own computer to follow this guide completely for free!

### 1. Attach a computer to KubeSail#

The first question when self-hosting is: What computer am I going to use as my server?

#### I’ll use…#

A PiBox
A spare PC I own
A Cloud Provider

The PiBox is our custom-designed self-hosting hardware. Order a PiBox at pibox.io, plug it in, scan the QR code on the screen, and start self-hosting! See the PiBox documentation for more details!

Plug and Play#
Plug in Ethernet
Plug in Power
Toggle the switch located on the power cable
Grab a coffee (or just wait about 30 seconds)
Scan the QR code on the screen to continue!

If for some reason setup fails, please let us know! You can toggle the power to the PiBox in order to get a new QR code.

#### Plug and Play#

Plug in Ethernet
Plug in Power
Toggle the switch located on the power cable
Grab a coffee (or just wait about 30 seconds)
Scan the QR code on the screen to continue!

If for some reason setup fails, please let us know! You can toggle the power to the PiBox in order to get a new QR code.

#### a. Install Linux#

We recommend Debian 11, although most Linux distributions should work fine. See the Debian install guide or this tutorial from tecadmin. If you need a hand, our community might be able to help: join discord.

#### b. Install Kubernetes#

We recommend k3s which is very easy to install:

curl -sfL https://get.k3s.io | sh -

#### c. Attach to KubeSail#

Visit the KubeSail Dashboard, click “Clusters”, then Add Cluster. Choose “Bring your Own” and run the command that begins with kubectl create -f. Your new cluster should appear on the dashboard in a few moments!

### 2. Verify Cluster#

If you’ve scanned the QR code on your PiBox, you can skip this step, otherwise, choose a name for your server and click Verify Cluster! This will attach your server to KubeSail. Checkout the core features or just install some apps and get started!

### 3. Install an App#

Visit the Template Store, where you can browse a selection of easy-to-install self-hosting apps. The majority of the apps in our Template Store are open-source applications, so please remember to support the authors of the apps you like! We plan on offering ways to directly donate to creators you like in the future.

Let’s choose Photostructure, a lightweight photo-manager that works great with the KubeSail App.

Click Launch Template, wait a moment while the app installs, and you should see a usable URL:

### 4. Congratulations!#

Forgive us for the prequel meme. Still - we’ve gotten a lot working under the hood! You now have:

A working Google Photos alternative
A way to forward internet traffic to your device
A platform for hosting websites and apps from home

A valid SSL certificate for your built-in k8g8.com addresses
Automatic dynamic DNS via built-in ksdns.io
A full Kubernetes cluster

If you’ve made it this far, we’d love it if you’d join our community chat on Discord. If discord isn’t your style, your feedback would still be greatly appreciated at support@kubesail.com.
