import base64
import json
import math
import multiprocessing as mp
import queue
import random
import struct
import time
import traceback
import wasmtime

wat = r"""(module
  (type (;0;) (func (param i32) (result i32)))
  (type (;1;) (func))
  (type (;2;) (func (param i32 i32 i32 i32)))
  (type (;3;) (func (param i32 i32) (result i32)))
  (type (;4;) (func (param i32 i32)))
  (type (;5;) (func (param i32 i32 i32) (result i32)))
  (type (;6;) (func (param i32)))
  (import "env" "abort" (func (;0;) (type 2)))
  (func (;1;) (type 3) (param i32 i32) (result i32)
    (local i32 i32 i32 i32 i32 i32)
    local.get 0
    i32.const 1073741804
    i32.gt_u
    if  ;; label = @1
      i32.const 1616
      i32.const 1680
      i32.const 86
      i32.const 30
      call 0
      unreachable
    end
    local.get 0
    i32.const 16
    i32.add
    local.tee 4
    i32.const 1073741820
    i32.gt_u
    if  ;; label = @1
      i32.const 1616
      i32.const 1680
      i32.const 33
      i32.const 29
      call 0
      unreachable
    end
    global.get 0
    local.set 3
    global.get 0
    i32.const 4
    i32.add
    local.tee 2
    local.get 4
    i32.const 19
    i32.add
    i32.const -16
    i32.and
    i32.const 4
    i32.sub
    local.tee 4
    i32.add
    local.tee 5
    memory.size
    local.tee 6
    i32.const 16
    i32.shl
    i32.const 15
    i32.add
    i32.const -16
    i32.and
    local.tee 7
    i32.gt_u
    if  ;; label = @1
      local.get 6
      local.get 5
      local.get 7
      i32.sub
      i32.const 65535
      i32.add
      i32.const -65536
      i32.and
      i32.const 16
      i32.shr_u
      local.tee 7
      local.get 6
      local.get 7
      i32.gt_s
      select
      memory.grow
      i32.const 0
      i32.lt_s
      if  ;; label = @2
        local.get 7
        memory.grow
        i32.const 0
        i32.lt_s
        if  ;; label = @3
          unreachable
        end
      end
    end
    local.get 5
    global.set 0
    local.get 3
    local.get 4
    i32.store
    local.get 2
    i32.const 4
    i32.sub
    local.tee 3
    i32.const 0
    i32.store offset=4
    local.get 3
    i32.const 0
    i32.store offset=8
    local.get 3
    local.get 1
    i32.store offset=12
    local.get 3
    local.get 0
    i32.store offset=16
    local.get 2
    i32.const 16
    i32.add)
  (func (;2;) (type 4) (param i32 i32)
    (local i32)
    local.get 1
    local.set 2
    loop  ;; label = @1
      local.get 2
      if  ;; label = @2
        local.get 0
        local.tee 1
        i32.const 1
        i32.add
        local.set 0
        local.get 1
        i32.const 0
        i32.store8
        local.get 2
        i32.const 1
        i32.sub
        local.set 2
        br 1 (;@1;)
      end
    end)
  (func (;3;) (type 0) (param i32) (result i32)
    (local i32)
    local.get 0
    i32.const 1073741820
    i32.gt_u
    if  ;; label = @1
      i32.const 1504
      i32.const 1552
      i32.const 52
      i32.const 43
      call 0
      unreachable
    end
    local.get 0
    i32.const 1
    call 1
    local.tee 1
    local.get 0
    call 2
    local.get 1)
  (func (;4;) (type 5) (param i32 i32 i32) (result i32)
    (local i32 i32 i32 i32 i32 i32 i32 i32 i32 i32 i32 i32 i32 i32 i32 i32 i32 i32 i32 i32 i32)
    local.get 0
    i32.const 20
    i32.sub
    i32.load offset=16
    i32.const 64
    i32.ne
    if  ;; label = @1
      i32.const 1
      call 3
      return
    end
    i32.const 64
    i32.const 4
    call 1
    local.tee 3
    i32.const 64
    call 2
    i32.const -1
    local.get 2
    local.get 0
    i32.load offset=60
    local.tee 2
    i32.add
    local.tee 4
    local.get 2
    local.get 4
    i32.gt_u
    select
    local.set 21
    loop  ;; label = @1
      local.get 2
      local.get 21
      i32.lt_u
      if  ;; label = @2
        local.get 0
        local.get 2
        i32.store offset=60
        i32.const 1779033703
        local.set 9
        i32.const -1150833019
        local.set 10
        i32.const 1013904242
        local.set 11
        i32.const -1521486534
        local.set 12
        i32.const 1359893119
        local.set 4
        i32.const -1694144372
        local.set 7
        i32.const 528734635
        local.set 5
        i32.const 1541459225
        local.set 6
        i32.const 1779033703
        local.set 13
        i32.const -1150833019
        local.set 14
        i32.const 1013904242
        local.set 8
        i32.const -1521486534
        local.set 15
        i32.const 0
        local.set 16
        i32.const 0
        local.set 17
        i32.const 64
        local.set 18
        i32.const 11
        local.set 19
        i32.const 0
        local.set 20
        loop  ;; label = @3
          local.get 20
          i32.const 112
          i32.lt_u
          if  ;; label = @4
            local.get 0
            local.get 20
            i32.const 2
            i32.shl
            local.tee 22
            i32.const 1024
            i32.add
            i32.load
            i32.const 2
            i32.shl
            i32.add
            i32.load
            local.get 4
            local.get 9
            i32.add
            i32.add
            local.tee 9
            local.get 16
            i32.xor
            i32.const 16
            i32.rotr
            local.tee 16
            local.get 13
            i32.add
            local.tee 13
            local.get 4
            i32.xor
            i32.const 12
            i32.rotr
            local.tee 4
            local.get 0
            local.get 22
            i32.const 1028
            i32.add
            i32.load
            i32.const 2
            i32.shl
            i32.add
            i32.load
            local.get 4
            local.get 9
            i32.add
            i32.add
            local.tee 9
            local.get 16
            i32.xor
            i32.const 8
            i32.rotr
            local.tee 16
            local.get 13
            i32.add
            local.tee 13
            i32.xor
            i32.const 7
            i32.rotr
            local.set 4
            local.get 0
            local.get 22
            i32.const 1040
            i32.add
            i32.load
            i32.const 2
            i32.shl
            i32.add
            i32.load
            local.get 5
            local.get 11
            i32.add
            i32.add
            local.tee 11
            local.get 18
            i32.xor
            i32.const 16
            i32.rotr
            local.tee 18
            local.get 8
            i32.add
            local.tee 8
            local.get 5
            i32.xor
            i32.const 12
            i32.rotr
            local.tee 5
            local.get 0
            local.get 22
            i32.const 1044
            i32.add
            i32.load
            i32.const 2
            i32.shl
            i32.add
            i32.load
            local.get 5
            local.get 11
            i32.add
            i32.add
            local.tee 11
            local.get 18
            i32.xor
            i32.const 8
            i32.rotr
            local.tee 18
            local.get 8
            i32.add
            local.tee 5
            i32.xor
            i32.const 7
            i32.rotr
            local.set 23
            local.get 0
            local.get 22
            i32.const 1048
            i32.add
            i32.load
            i32.const 2
            i32.shl
            i32.add
            i32.load
            local.get 6
            local.get 12
            i32.add
            i32.add
            local.tee 8
            local.get 19
            i32.xor
            i32.const 16
            i32.rotr
            local.tee 19
            local.get 15
            i32.add
            local.tee 15
            local.get 6
            i32.xor
            i32.const 12
            i32.rotr
            local.tee 6
            local.get 0
            local.get 22
            i32.const 1052
            i32.add
            i32.load
            i32.const 2
            i32.shl
            i32.add
            i32.load
            local.get 6
            local.get 8
            i32.add
            i32.add
            local.tee 12
            local.get 19
            i32.xor
            i32.const 8
            i32.rotr
            local.tee 8
            local.get 15
            i32.add
            local.tee 15
            i32.xor
            i32.const 7
            i32.rotr
            local.set 6
            local.get 0
            local.get 22
            i32.const 1056
            i32.add
            i32.load
            i32.const 2
            i32.shl
            i32.add
            i32.load
            local.get 0
            local.get 22
            i32.const 1032
            i32.add
            i32.load
            i32.const 2
            i32.shl
            i32.add
            i32.load
            local.get 7
            local.get 10
            i32.add
            i32.add
            local.tee 10
            local.get 17
            i32.xor
            i32.const 16
            i32.rotr
            local.tee 17
            local.get 14
            i32.add
            local.tee 14
            local.get 7
            i32.xor
            i32.const 12
            i32.rotr
            local.tee 7
            local.get 0
            local.get 22
            i32.const 1036
            i32.add
            i32.load
            i32.const 2
            i32.shl
            i32.add
            i32.load
            local.get 7
            local.get 10
            i32.add
            i32.add
            local.tee 10
            local.get 17
            i32.xor
            i32.const 8
            i32.rotr
            local.tee 17
            local.get 14
            i32.add
            local.tee 14
            i32.xor
            i32.const 7
            i32.rotr
            local.tee 7
            local.get 9
            i32.add
            i32.add
            local.tee 9
            local.get 8
            i32.xor
            i32.const 16
            i32.rotr
            local.tee 8
            local.get 5
            i32.add
            local.tee 5
            local.get 8
            local.get 0
            local.get 22
            i32.const 1060
            i32.add
            i32.load
            i32.const 2
            i32.shl
            i32.add
            i32.load
            local.get 5
            local.get 7
            i32.xor
            i32.const 12
            i32.rotr
            local.tee 5
            local.get 9
            i32.add
            i32.add
            local.tee 9
            i32.xor
            i32.const 8
            i32.rotr
            local.tee 19
            i32.add
            local.tee 8
            local.get 5
            i32.xor
            i32.const 7
            i32.rotr
            local.set 7
            local.get 0
            local.get 22
            i32.const 1064
            i32.add
            i32.load
            i32.const 2
            i32.shl
            i32.add
            i32.load
            local.get 10
            local.get 23
            i32.add
            i32.add
            local.tee 5
            local.get 16
            i32.xor
            i32.const 16
            i32.rotr
            local.tee 10
            local.get 15
            i32.add
            local.tee 15
            local.get 23
            i32.xor
            i32.const 12
            i32.rotr
            local.tee 16
            local.get 15
            local.get 10
            local.get 0
            local.get 22
            i32.const 1068
            i32.add
            i32.load
            i32.const 2
            i32.shl
            i32.add
            i32.load
            local.get 5
            local.get 16
            i32.add
            i32.add
            local.tee 10
            i32.xor
            i32.const 8
            i32.rotr
            local.tee 16
            i32.add
            local.tee 15
            i32.xor
            i32.const 7
            i32.rotr
            local.set 5
            local.get 0
            local.get 22
            i32.const 1072
            i32.add
            i32.load
            i32.const 2
            i32.shl
            i32.add
            i32.load
            local.get 6
            local.get 11
            i32.add
            i32.add
            local.tee 11
            local.get 17
            i32.xor
            i32.const 16
            i32.rotr
            local.tee 17
            local.get 13
            i32.add
            local.tee 13
            local.get 6
            i32.xor
            i32.const 12
            i32.rotr
            local.tee 6
            local.get 13
            local.get 17
            local.get 0
            local.get 22
            i32.const 1076
            i32.add
            i32.load
            i32.const 2
            i32.shl
            i32.add
            i32.load
            local.get 6
            local.get 11
            i32.add
            i32.add
            local.tee 11
            i32.xor
            i32.const 8
            i32.rotr
            local.tee 17
            i32.add
            local.tee 13
            i32.xor
            i32.const 7
            i32.rotr
            local.set 6
            local.get 0
            local.get 22
            i32.const 1080
            i32.add
            i32.load
            i32.const 2
            i32.shl
            i32.add
            i32.load
            local.get 4
            local.get 12
            i32.add
            i32.add
            local.tee 12
            local.get 18
            i32.xor
            i32.const 16
            i32.rotr
            local.tee 18
            local.get 14
            i32.add
            local.tee 14
            local.get 4
            i32.xor
            i32.const 12
            i32.rotr
            local.tee 4
            local.get 14
            local.get 18
            local.get 0
            local.get 22
            i32.const 1084
            i32.add
            i32.load
            i32.const 2
            i32.shl
            i32.add
            i32.load
            local.get 4
            local.get 12
            i32.add
            i32.add
            local.tee 12
            i32.xor
            i32.const 8
            i32.rotr
            local.tee 18
            i32.add
            local.tee 14
            i32.xor
            i32.const 7
            i32.rotr
            local.set 4
            local.get 20
            i32.const 16
            i32.add
            local.set 20
            br 1 (;@3;)
          end
        end
        local.get 3
        local.get 9
        i32.store
        local.get 3
        local.get 10
        i32.store offset=4
        local.get 3
        local.get 11
        i32.store offset=8
        local.get 3
        local.get 12
        i32.store offset=12
        local.get 3
        local.get 4
        i32.store offset=16
        local.get 3
        local.get 7
        i32.store offset=20
        local.get 3
        local.get 5
        i32.store offset=24
        local.get 3
        local.get 6
        i32.store offset=28
        local.get 3
        local.get 13
        i32.store offset=32
        local.get 3
        local.get 14
        i32.store offset=36
        local.get 3
        local.get 8
        i32.store offset=40
        local.get 3
        local.get 15
        i32.store offset=44
        local.get 3
        local.get 16
        i32.store offset=48
        local.get 3
        local.get 17
        i32.store offset=52
        local.get 3
        local.get 18
        i32.store offset=56
        local.get 3
        local.get 19
        i32.store offset=60
        local.get 3
        local.get 3
        i32.load
        local.get 3
        i32.load offset=32
        i32.xor
        i32.store
        local.get 3
        i32.load
        local.get 1
        i32.lt_u
        if  ;; label = @3
          local.get 3
          return
        end
        local.get 2
        i32.const 1
        i32.add
        local.set 2
        br 1 (;@1;)
      end
    end
    i32.const 0
    call 3)
  (func (;5;) (type 0) (param i32) (result i32)
    local.get 0)
  (func (;6;) (type 6) (param i32)
    nop)
  (func (;7;) (type 1)
    nop)
  (func (;8;) (type 1)
    i32.const 1820
    global.set 0)
  (memory (;0;) 1)
  (global (;0;) (mut i32) (i32.const 0))
  (global (;1;) i32 (i32.const 1792))
  (export "solveBlake3" (func 4))
  (export "__new" (func 1))
  (export "__pin" (func 5))
  (export "__unpin" (func 6))
  (export "__collect" (func 7))
  (export "__rtti_base" (global 1))
  (export "memory" (memory 0))
  (start 8)
  (data (;0;) (i32.const 1028) "\01\00\00\00\02\00\00\00\03\00\00\00\04\00\00\00\05\00\00\00\06\00\00\00\07\00\00\00\08\00\00\00\09\00\00\00\0a\00\00\00\0b\00\00\00\0c\00\00\00\0d\00\00\00\0e\00\00\00\0f\00\00\00\02\00\00\00\06\00\00\00\03\00\00\00\0a\00\00\00\07\00\00\00\00\00\00\00\04\00\00\00\0d\00\00\00\01\00\00\00\0b\00\00\00\0c\00\00\00\05\00\00\00\09\00\00\00\0e\00\00\00\0f\00\00\00\08\00\00\00\03\00\00\00\04\00\00\00\0a\00\00\00\0c\00\00\00\0d\00\00\00\02\00\00\00\07\00\00\00\0e\00\00\00\06\00\00\00\05\00\00\00\09\00\00\00\00\00\00\00\0b\00\00\00\0f\00\00\00\08\00\00\00\01\00\00\00\0a\00\00\00\07\00\00\00\0c\00\00\00\09\00\00\00\0e\00\00\00\03\00\00\00\0d\00\00\00\0f\00\00\00\04\00\00\00\00\00\00\00\0b\00\00\00\02\00\00\00\05\00\00\00\08\00\00\00\01\00\00\00\06\00\00\00\0c\00\00\00\0d\00\00\00\09\00\00\00\0b\00\00\00\0f\00\00\00\0a\00\00\00\0e\00\00\00\08\00\00\00\07\00\00\00\02\00\00\00\05\00\00\00\03\00\00\00\00\00\00\00\01\00\00\00\06\00\00\00\04\00\00\00\09\00\00\00\0e\00\00\00\0b\00\00\00\05\00\00\00\08\00\00\00\0c\00\00\00\0f\00\00\00\01\00\00\00\0d\00\00\00\03\00\00\00\00\00\00\00\0a\00\00\00\02\00\00\00\06\00\00\00\04\00\00\00\07\00\00\00\0b\00\00\00\0f\00\00\00\05\00\00\00\00\00\00\00\01\00\00\00\09\00\00\00\08\00\00\00\06\00\00\00\0e\00\00\00\0a\00\00\00\02\00\00\00\0c\00\00\00\03\00\00\00\04\00\00\00\07\00\00\00\0d")
  (data (;1;) (i32.const 1484) ",")
  (data (;2;) (i32.const 1496) "\02\00\00\00\1c\00\00\00I\00n\00v\00a\00l\00i\00d\00 \00l\00e\00n\00g\00t\00h")
  (data (;3;) (i32.const 1532) "<")
  (data (;4;) (i32.const 1544) "\02\00\00\00&\00\00\00~\00l\00i\00b\00/\00a\00r\00r\00a\00y\00b\00u\00f\00f\00e\00r\00.\00t\00s")
  (data (;5;) (i32.const 1596) "<")
  (data (;6;) (i32.const 1608) "\02\00\00\00(\00\00\00A\00l\00l\00o\00c\00a\00t\00i\00o\00n\00 \00t\00o\00o\00 \00l\00a\00r\00g\00e")
  (data (;7;) (i32.const 1660) "<")
  (data (;8;) (i32.const 1672) "\02\00\00\00\1e\00\00\00~\00l\00i\00b\00/\00r\00t\00/\00s\00t\00u\00b\00.\00t\00s")
  (data (;9;) (i32.const 1724) "<")
  (data (;10;) (i32.const 1736) "\02\00\00\00&\00\00\00~\00l\00i\00b\00/\00s\00t\00a\00t\00i\00c\00a\00r\00r\00a\00y\00.\00t\00s")
  (data (;11;) (i32.const 1792) "\05\00\00\00 \00\00\00 \00\00\00 \00\00\00\00\00\00\00$\01"))
"""

target = 32_000_000
mode = "active"

def encode(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).decode("ascii")


def i32(value: int) -> int:
    value &= 0xFFFFFFFF
    return value - 0x1_0000_0000 if value >= 0x8000_0000 else value


def make_config(threshold: int, submission_nonce: int, context_nonce: int, context_ts: int) -> bytes:
    seconds, milliseconds = divmod(context_ts, 1000)
    return struct.pack(
        "<IHBBHHIII",
        seconds & 0xFFFFFFFF, milliseconds,
        1, 2 if mode == "active" else 1,
        1, 1, threshold, context_nonce, submission_nonce,
    )


def wasm_worker(jobs, results, stop, config, threshold, attempts):
    try:
        engine = wasmtime.Engine()
        module = wasmtime.Module(engine, wat)
        store = wasmtime.Store(engine)
        linker = wasmtime.Linker(engine)
        abort_type = wasmtime.FuncType([wasmtime.ValType.i32()] * 4, [])

        def abort(a, b, c, d):
            raise Exception(f"WASM abort: {a}, {b}, {c}, {d}")

        linker.define(store, "env", "abort", wasmtime.Func(store, abort_type, abort))
        instance = linker.instantiate(store, module)
        exports = instance.exports(store)
        memory = exports["memory"]
        alloc = exports["__new"]
        solve = exports["solveBlake3"]

        ptr = alloc(store, 64, 1)
        while not stop.is_set():
            try:
                number = jobs.get_nowait()
            except queue.Empty:
                break

            buffer = bytearray(64)
            buffer[:24] = config
            buffer[56] = number
            buffer[57] = 2
            buffer[59] = 0
            memory.write(store, buffer, start=ptr)

            started = time.perf_counter()
            result_ptr = solve(store, ptr, i32(threshold), i32(attempts))
            elapsed_ms = (time.perf_counter() - started) * 1000.0
            out = bytes(memory.read(store, start=ptr, stop=ptr + 64))

            if result_ptr == 0:
                results.put((number, None, elapsed_ms, None))
                continue
            returned_bytes = struct.unpack("<I", memory.read(store, start=result_ptr - 4, stop=result_ptr))[0]
            if returned_bytes < 8:
                results.put((number, None, elapsed_ms, None))
                continue

            nonce = struct.unpack_from("<I", out, 60)[0]
            rate = nonce / (elapsed_ms + 0.5) * 1000.0
            results.put((number, out[56:64], rate))

    except Exception:
        results.put(("ERROR", traceback.format_exc(), None))


def solve(context_nonce: int, context_ts: int):
    nonce = random.getrandbits(32)
    divisor = 16 if mode == "passive" else 36
    target_per_task = max(math.ceil(target / divisor), 100_000)
    task_count = math.ceil(target / target_per_task) + 2 - 1
    if task_count > 256:
        raise Exception(f"Invalid pow distribution: {task_count} > 256")
    threshold = 0xFFFFFFFF // target_per_task
    value_per_result = 0xFFFFFFFF // threshold
    config = make_config(threshold, nonce, context_nonce, context_ts)
    jobs = mp.get_context("spawn").Queue()
    results = mp.get_context("spawn").Queue()
    stop = mp.get_context("spawn").Event()
    for number in range(task_count):
        jobs.put(number)
    worker_count = min(2, task_count)
    workers = [
        mp.get_context("spawn").Process(
            target=wasm_worker,
            args=(jobs, results, stop, config, threshold, 0xFFFFFFFF),
            daemon=True,
        )
        for _ in range(worker_count)
    ]

    for worker in workers:
        worker.start()

    finished = 0
    collected = []
    value_total = 0
    try:
        while finished < task_count and value_total < target:
            try:
                number, data, _, wall_rate = results.get(timeout=0.5)
            except queue.Empty:
                if not any(w.is_alive() for w in workers):
                    raise Exception("Workers exited before enough valid solutions were collected")
                continue

            if number == "ERROR":
                raise Exception(f"WASM worker failed:\n{data}")
            finished += 1
            if data is None:
                continue

            collected.append((data, wall_rate))
            value_total += value_per_result
    finally:
        stop.set()
        for worker in workers:
            if worker.is_alive():
                worker.terminate()
        for worker in workers:
            worker.join(timeout=2)
        jobs.close()
        results.close()

    if value_total < target:
        raise Exception(f"PoW target not reached: {value_total}/{target}")

    solutions_bytes = b"".join(data for data, _ in collected)
    valid_rates = [rate for _, rate in collected if rate is not None]
    average_rate = sum(valid_rates) / len(valid_rates) if valid_rates else 0.0
    meta = {
        "hash_rate_wall": average_rate,
        "hash_rate_accumulated": average_rate,
    }
    meta64 = encode(json.dumps(meta, separators=(",", ":")).encode("utf-8"))
    return f"{encode(config)}.{encode(solutions_bytes)}.{meta64}"


if __name__ == "__main__":
    mp.freeze_support()
    print(solve(749099763, 1795486625711))
