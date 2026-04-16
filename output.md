satri@satriags MINGW64 /d/WWW_PROJECT/taiwan_mobile
$ pwsh -NoProfile -Command "python .\\main.py"
2026-04-16 14:00:27,353 INFO task_system.executor task_start user=alice action=sync target=/data/x
2026-04-16 14:00:27,353 INFO task_system.actions sync target=/data/x params={'dry_run': True}
2026-04-16 14:00:27,353 INFO task_system.executor task_done user=alice action=sync target=/data/x
2026-04-16 14:00:27,354 INFO task_system.executor task_start user=bob action=backup target=/srv/y
2026-04-16 14:00:27,354 INFO task_system.actions backup target=/srv/y params={'compress': 'zstd'}
2026-04-16 14:00:27,354 INFO task_system.executor task_done user=bob action=backup target=/srv/y
2026-04-16 14:00:27,354 INFO task_system.executor task_start user=alice action=delete target=/tmp/z
2026-04-16 14:00:27,354 INFO task_system.actions delete target=/tmp/z params={'recursive': False}
2026-04-16 14:00:27,355 INFO task_system.executor task_done user=alice action=delete target=/tmp/z
2026-04-16 14:00:27,354 INFO task_system.executor task_start user=alice action=delete target=/tmp/z
2026-04-16 14:00:27,354 INFO task_system.actions delete target=/tmp/z params={'recursive': False}
2026-04-16 14:00:27,355 INFO task_system.executor task_done user=alice action=delete target=/tmp/z
2026-04-16 14:00:27,354 INFO task_system.actions delete target=/tmp/z params={'recursive': False}
2026-04-16 14:00:27,355 INFO task_system.executor task_done user=alice action=delete target=/tmp/z
2026-04-16 14:00:27,355 INFO task_system.executor task_done user=alice action=delete target=/tmp/z

satri@satriags MINGW64 /d/WWW_PROJECT/taiwan_mobile
$ pwsh -NoProfile -Command "python -m unittest discover -s tests -p 'test_*.py'"
quota_exceeded user=alice quota=1 executed=1
..
----------------------------------------------------------------------
Ran 2 tests in 0.001s

OK


