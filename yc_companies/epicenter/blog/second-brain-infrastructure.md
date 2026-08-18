# Karpathy's second brain is a folder. Here's what's missing. - Epicenter

**URL:** https://epicenter.so/blog/second-brain-infrastructure/
**Description:** The idea is great. Three folders and a schema file. But it breaks the moment you use two devices:and I think we can fix that without losing the simplicity.

---

## Karpathy's second brain is a folder. Here's what's missing.

### The walls

It’s one laptop. That’s the first one. You edit a wiki article on your desktop, then open your laptop on the couch, and you’re looking at stale files. You can hack around this with iCloud or Dropbox, but file-level sync doesn’t understand content:if you edit the same file from two places, you get a conflict, and now you’re manually merging markdown at 11pm.

There’s no structured querying. Ripgrep is great, and I use it constantly, but try asking “all notes tagged #project that I haven’t looked at in 30 days.” That’s a SQL query, not a text search. Karpathy’s system doesn’t have a way to express that without writing a custom script every time.

There’s no encryption. Your raw/ folder sits as plaintext on disk. If you’re dumping medical notes, financial records, or anything genuinely private in there, you’re trusting your disk encryption and nothing else. If you ever sync it anywhere, it’s exposed.

And the schema file is a gentleman’s agreement. CLAUDE.md tells the AI what to do, but nothing enforces it. The AI can write inbox instead of raw and your system silently drifts. Over months, the wiki accumulates contradictions and nobody notices until the monthly health check:which, let’s be honest, you’ll forget to run.

### What we’re building differently

Epicenter uses Yjs, a CRDT library, as the single source of truth. CRDTs are data structures designed for exactly this problem:multiple devices editing the same data, merging automatically, no conflicts. Two people (or two of your devices) editing the same note at the same time always produces a valid merge. No “which version wins?” conversations.

The trick that makes this feel like Karpathy’s system: Yjs materializes down to plain files. The markdown files are still there. Still greppable. Still openable in Obsidian. But underneath, the CRDT handles sync and conflict resolution. Edit from your phone, edit from your laptop:the Yjs layer merges it.

It also materializes down to SQLite, which is where structured queries come in:

epicenter query "SELECT * FROM notes WHERE EXISTS (SELECT 1 FROM json_each(notes.tags) WHERE value = 'project') AND updated_at < date('now', '-30 days')"

That’s the epicenter CLI. Karpathy’s monthly health check becomes a script you can cron instead of a prompt you remember to type.

Schemas are typed and enforced at runtime, not just documented:

### The honest trade-off

Karpathy’s system is simpler. Three folders and a text file. Anyone can set it up in five minutes. Epicenter adds a library, a sync server, a CLI, a schema definition. That’s real complexity. If you’re one person on one laptop who never needs structured queries and never puts anything sensitive in your notes, Karpathy’s system is probably the right call.

But I have a phone and a laptop. I want to search my notes by date and tag, not just by keyword. I have notes I’d rather keep on infrastructure I control. And I definitely want to automate things:a weekly digest, a health check, a script that surfaces stuff I’ve forgotten about. For me, the infrastructure overhead is worth it because the alternative is doing all of that by hand, badly, forever.

The markdown files are still there. You can still grep them. You can still open them in Obsidian. The CRDT layer is invisible until you need it:and then it’s exactly what you needed.

If you want to look at the code: github.com/EpicenterHQ/epicenter. The workspace library is at packages/workspace. The developer toolkit is MIT; the apps and sync server are AGPL. Fork it, break it, build your own second brain on top of it.
