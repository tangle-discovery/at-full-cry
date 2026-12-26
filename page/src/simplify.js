import {clock} from './slice.js';
// Made by pack/simplify_make.mjs from meshoptimizer 1.0 (MIT licence, copyright 2016-2025 Arseny Kapoulkine); not to be edited by hand.

  var bufferView;
  var base64ReverseLookup = new Uint8Array(123/*'z'+1*/);
  for (var i = 25; i >= 0; --i) {
    base64ReverseLookup[48+i] = 52+i; // '0-9'
    base64ReverseLookup[65+i] = i; // 'A-Z'
    base64ReverseLookup[97+i] = 26+i; // 'a-z'
  }
  base64ReverseLookup[43] = 62; // '+'
  base64ReverseLookup[47] = 63; // '/'
  /** @noinline Inlining this function would mean expanding the base64 string 4x times in the source code, which Closure seems to be happy to do. */
  function base64DecodeToExistingUint8Array(uint8Array, offset, b64) {
    var b1, b2, i = 0, j = offset, bLength = b64.length, end = offset + (bLength*3>>2) - (b64[bLength-2] == '=') - (b64[bLength-1] == '=');
    for (; i < bLength; i += 4) {
      b1 = base64ReverseLookup[b64.charCodeAt(i+1)];
      b2 = base64ReverseLookup[b64.charCodeAt(i+2)];
      uint8Array[j++] = base64ReverseLookup[b64.charCodeAt(i)] << 2 | b1 >> 4;
      if (j < end) uint8Array[j++] = b1 << 4 | b2 >> 2;
      if (j < end) uint8Array[j++] = b2 << 6 | base64ReverseLookup[b64.charCodeAt(i+3)];
    }
    return uint8Array;
  }
function initActiveSegments(imports) {
  base64DecodeToExistingUint8Array(bufferView, 1024, "//9/f///f3///39///9/////f////3//AAAAAAAAAAABAAAAAgAAAAAAAAABAAAAAQAAAAI=");
  base64DecodeToExistingUint8Array(bufferView, 1088, "AQEBAQEAAQAAAQAAAQABAAAAAQE=");
  base64DecodeToExistingUint8Array(bufferView, 1120, "AQEBAQEBAAEAAAEBAQABAQAAAAABAAE=");
  base64DecodeToExistingUint8Array(bufferView, 1160, "AQAAAAIAAACglA==");
}
function asmFunc(imports) {
 var buffer = new ArrayBuffer(65536);
 var HEAP8 = new Int8Array(buffer);
 var HEAP16 = new Int16Array(buffer);
 var HEAP32 = new Int32Array(buffer);
 var HEAPU8 = new Uint8Array(buffer);
 var HEAPU16 = new Uint16Array(buffer);
 var HEAPU32 = new Uint32Array(buffer);
 var HEAPF32 = new Float32Array(buffer);
 var HEAPF64 = new Float64Array(buffer);
 var Math_imul = Math.imul;
 var Math_fround = Math.fround;
 var Math_abs = Math.abs;
 var Math_clz32 = Math.clz32;
 var Math_min = Math.min;
 var Math_max = Math.max;
 var Math_floor = Math.floor;
 var Math_ceil = Math.ceil;
 var Math_trunc = Math.trunc;
 var Math_sqrt = Math.sqrt;
 var global$0 = 38048;
 function* $1($0, $1_1, $2, $3, $4) {
  var $5 = 0, $6 = 0, $7_1 = 0, $8_1 = 0, $9 = 0, $10_1 = 0;
  $8_1 = HEAP32[$0 + 4 >> 2];
  $9 = $10(HEAP32[$0 >> 2] + 4 | 0, 0, $3 << 2);
  $10_1 = ($2 >>> 0) / 3 | 0;
  block : {
   if (!$2) {
    break block
   }
   if ($4) {
    $5 = $1_1;
    $6 = $2;
    while (1) {
     $7_1 = (HEAP32[(HEAP32[$5 >> 2] << 2) + $4 >> 2] << 2) + $9 | 0;
     HEAP32[$7_1 >> 2] = HEAP32[$7_1 >> 2] + 1;
     $5 = $5 + 4 | 0;
     $6 = $6 - 1 | 0;
     if ($6) {
      continue
     }
     break;
    };
    break block;
   }
   $5 = $1_1;
   $6 = $2;
   while (1) {
    $7_1 = (HEAP32[$5 >> 2] << 2) + $9 | 0;
    HEAP32[$7_1 >> 2] = HEAP32[$7_1 >> 2] + 1;
    $5 = $5 + 4 | 0;
    $6 = $6 - 1 | 0;
    if ($6) {
     continue
    }
    break;
   };
  }
  if ($3) {
   $6 = 0;
   $5 = $9;
   while (1) {
    $7_1 = HEAP32[$5 >> 2];
    HEAP32[$5 >> 2] = $6;
    $5 = $5 + 4 | 0;
    $6 = $6 + $7_1 | 0;
    $3 = $3 - 1 | 0;
    if ($3) {
     continue
    }
    break;
   };
  }
  if ($2 >>> 0 >= 3) {
   while (1) {
    $5 = HEAP32[$1_1 + 8 >> 2];
    $6 = HEAP32[$1_1 + 4 >> 2];
    $3 = HEAP32[$1_1 >> 2];
    if ($4) {
     $5 = HEAP32[($5 << 2) + $4 >> 2];
     $6 = HEAP32[($6 << 2) + $4 >> 2];
     $3 = HEAP32[($3 << 2) + $4 >> 2];
    }
    $7_1 = ($3 << 2) + $9 | 0;
    HEAP32[(HEAP32[$7_1 >> 2] << 3) + $8_1 >> 2] = $6;
    HEAP32[((HEAP32[$7_1 >> 2] << 3) + $8_1 | 0) + 4 >> 2] = $5;
    HEAP32[$7_1 >> 2] = HEAP32[$7_1 >> 2] + 1;
    $7_1 = ($6 << 2) + $9 | 0;
    HEAP32[(HEAP32[$7_1 >> 2] << 3) + $8_1 >> 2] = $5;
    HEAP32[((HEAP32[$7_1 >> 2] << 3) + $8_1 | 0) + 4 >> 2] = $3;
    HEAP32[$7_1 >> 2] = HEAP32[$7_1 >> 2] + 1;
    $5 = ($5 << 2) + $9 | 0;
    HEAP32[(HEAP32[$5 >> 2] << 3) + $8_1 >> 2] = $3;
    HEAP32[((HEAP32[$5 >> 2] << 3) + $8_1 | 0) + 4 >> 2] = $6;
    HEAP32[$5 >> 2] = HEAP32[$5 >> 2] + 1;
    $1_1 = $1_1 + 12 | 0;
    $10_1 = $10_1 - 1 | 0;
    if ($10_1) {
     continue
    }
    break;
   }
  }
  HEAP32[HEAP32[$0 >> 2] >> 2] = 0;
 }
 
 function* $7($0, $1_1, $2, $3, $4, $5, $6, $7_1, $8_1, $9) {
  $0 = $0 | 0;
  $1_1 = $1_1 | 0;
  $2 = $2 | 0;
  $3 = $3 | 0;
  $4 = $4 | 0;
  $5 = $5 | 0;
  $6 = $6 | 0;
  $7_1 = Math_fround($7_1);
  $8_1 = $8_1 | 0;
  $9 = $9 | 0;
  var $10_1 = Math_fround(0), $11_1 = Math_fround(0), $12_1 = 0, $13 = Math_fround(0), $14 = Math_fround(0), $15 = 0, $16 = 0, $17 = Math_fround(0), $18 = 0, $19 = 0, $20 = Math_fround(0), $21 = Math_fround(0), $22 = Math_fround(0), $23 = 0, $24 = 0, $25 = 0, $26 = Math_fround(0), $27 = Math_fround(0), $28 = Math_fround(0), $29 = 0, $30 = Math_fround(0), $31 = 0, $32 = 0, $33 = 0, $34 = Math_fround(0), $35 = 0, $36 = Math_fround(0), $37 = 0, $38 = Math_fround(0), $39 = 0, $40 = 0, $41 = 0, $42 = Math_fround(0), $43 = 0, $44 = 0, $45 = 0, $46 = Math_fround(0), $47 = 0, $48 = 0, $49 = Math_fround(0), $50 = Math_fround(0), $51 = 0, $52 = 0, $53 = 0, $54 = Math_fround(0), $55 = 0, $56 = 0, $57 = Math_fround(0), $58 = 0, $59 = Math_fround(0), $60 = Math_fround(0), $61 = 0, $62 = Math_fround(0), $63 = Math_fround(0), $64 = Math_fround(0), $65 = Math_fround(0), $66 = Math_fround(0), $67 = Math_fround(0), $68 = 0, $69 = 0, $70 = 0, $71 = 0, $72 = 0, $73 = 0, $74 = 0, $75 = Math_fround(0), $76 = Math_fround(0), $77 = Math_fround(0), $78 = Math_fround(0), $79 = Math_fround(0), $80 = 0, $81 = 0, $82 = 0, $83 = 0, $84 = 0, $85 = 0, $86 = 0, $87 = 0, $88 = 0, $89 = 0;
  $33 = $0;
  $23 = $2;
  $58 = $3;
  $18 = $4;
  $52 = $5;
  $53 = $6;
  $55 = $8_1;
  $80 = $9;
  $9 = 0;
  $8_1 = 0;
  $5 = 0;
  $15 = global$0 - 10496 | 0;
  global$0 = $15;
  $10($15 + 156 | 0, 0, 100);
  if (($0 | 0) != ($1_1 | 0)) {
   $2 = $2 << 2;
   block1 : {
    if (($0 | $1_1) & 3) {
     break block1
    }
    if ($2 >>> 0 >= 16) {
     while (1) {
      HEAP32[$0 >> 2] = HEAP32[$1_1 >> 2];
      HEAP32[$0 + 4 >> 2] = HEAP32[$1_1 + 4 >> 2];
      HEAP32[$0 + 8 >> 2] = HEAP32[$1_1 + 8 >> 2];
      HEAP32[$0 + 12 >> 2] = HEAP32[$1_1 + 12 >> 2];
      $1_1 = $1_1 + 16 | 0;
      $0 = $0 + 16 | 0;
      $2 = $2 - 16 | 0;
      if ($2 >>> 0 > 15) {
       continue
      }
      break;
     }
    }
    if ($2 >>> 0 < 4) {
     break block1
    }
    while (1) {
     HEAP32[$0 >> 2] = HEAP32[$1_1 >> 2];
     $1_1 = $1_1 + 4 | 0;
     $0 = $0 + 4 | 0;
     $2 = $2 - 4 | 0;
     if ($2 >>> 0 > 3) {
      continue
     }
     break;
    };
   }
   if ($2) {
    while (1) {
     HEAP8[$0 | 0] = HEAPU8[$1_1 | 0];
     $0 = $0 + 1 | 0;
     $1_1 = $1_1 + 1 | 0;
     $2 = $2 - 1 | 0;
     if ($2) {
      continue
     }
     break;
    }
   }
  }
  if ($55 & 2) {
   $0 = FUNCTION_TABLE[HEAP32[290]]($18 + 7 >>> 3 | 0) | 0;
   $1_1 = HEAP32[$15 + 252 >> 2];
   HEAP32[($15 + 156 | 0) + ($1_1 << 2) >> 2] = $0;
   HEAP32[$15 + 252 >> 2] = $1_1 + 1;
   $18 = 0;
   if ($23) {
    $1_1 = $33;
    $4 = $23;
    while (1) {
     HEAP8[(HEAP32[$1_1 >> 2] >>> 3 | 0) + $0 | 0] = 0;
     $1_1 = $1_1 + 4 | 0;
     $4 = $4 - 1 | 0;
     if ($4) {
      continue
     }
     break;
    };
    $1_1 = $33;
    $4 = $23;
    while (1) {
     $19 = HEAP32[$1_1 >> 2];
     $24 = ($19 >>> 3 | 0) + $0 | 0;
     $2 = $24;
     $24 = HEAPU8[$24 | 0];
     $19 = $19 & 7;
     HEAP8[$2 | 0] = $24 | 1 << $19;
     $18 = $18 + (($24 ^ -1) >>> $19 & 1) | 0;
     $1_1 = $1_1 + 4 | 0;
     $4 = $4 - 1 | 0;
     if ($4) {
      continue
     }
     break;
    };
    $0 = $18 >>> 0 > 1073741823 ? -1 : $18 << 2;
   } else {
    $0 = 0
   }
   $48 = FUNCTION_TABLE[HEAP32[290]]($0) | 0;
   $1_1 = HEAP32[$15 + 252 >> 2];
   HEAP32[($15 + 156 | 0) + ($1_1 << 2) >> 2] = $48;
   HEAP32[$15 + 252 >> 2] = $1_1 + 1;
   $4 = $18 + ($18 >>> 2 | 0) | 0;
   $0 = 1;
   while (1) {
    $1_1 = $0;
    $0 = $1_1 << 1;
    if ($1_1 >>> 0 < $4 >>> 0) {
     continue
    }
    break;
   };
   $4 = $1_1 << 2;
   $0 = FUNCTION_TABLE[HEAP32[290]]($1_1 >>> 0 > 1073741823 ? -1 : $4) | 0;
   $19 = HEAP32[$15 + 252 >> 2];
   HEAP32[($15 + 156 | 0) + ($19 << 2) >> 2] = $0;
   HEAP32[$15 + 252 >> 2] = $19 + 1;
   $3 = $10($0, 255, $4);
   if ($23) {
    $12_1 = $1_1 - 1 | 0;
    while (1) { if(--clock.n<0&&clock.up()) yield;
     $6 = ($9 << 2) + $33 | 0;
     $19 = HEAP32[$6 >> 2];
     $4 = $12_1 & Math_imul($19, 1540483477);
     $24 = ($4 << 2) + $3 | 0;
     $0 = HEAP32[$24 >> 2];
     block5 : {
      if (($0 | 0) != -1) {
       $1_1 = 1;
       while (1) {
        if (($19 | 0) == HEAP32[($0 << 2) + $48 >> 2]) {
         break block5
        }
        $0 = $1_1 + $4 | 0;
        $1_1 = $1_1 + 1 | 0;
        $4 = $0 & $12_1;
        $24 = ($4 << 2) + $3 | 0;
        $0 = HEAP32[$24 >> 2];
        if (($0 | 0) != -1) {
         continue
        }
        break;
       };
      }
      HEAP32[($39 << 2) + $48 >> 2] = $19;
      HEAP32[$24 >> 2] = $39;
      $0 = $39;
      $39 = $0 + 1 | 0;
     }
     HEAP32[$6 >> 2] = $0;
     $9 = $9 + 1 | 0;
     if (($23 | 0) != ($9 | 0)) {
      continue
     }
     break;
    };
   }
   FUNCTION_TABLE[HEAP32[291]]($3);
   HEAP32[$15 + 252 >> 2] = HEAP32[$15 + 252 >> 2] - 1;
  }
  $1_1 = $18 + 1 | 0;
  $9 = FUNCTION_TABLE[HEAP32[290]]($1_1 >>> 0 > 1073741823 ? -1 : $1_1 << 2) | 0;
  $1_1 = HEAP32[$15 + 252 >> 2];
  HEAP32[($15 + 156 | 0) + ($1_1 << 2) >> 2] = $9;
  HEAP32[$15 + 148 >> 2] = $9;
  HEAP32[$15 + 252 >> 2] = $1_1 + 1;
  $44 = FUNCTION_TABLE[HEAP32[290]]($23 >>> 0 > 536870911 ? -1 : $23 << 3) | 0;
  $1_1 = HEAP32[$15 + 252 >> 2];
  HEAP32[($15 + 156 | 0) + ($1_1 << 2) >> 2] = $44;
  HEAP32[$15 + 152 >> 2] = $44;
  HEAP32[$15 + 252 >> 2] = $1_1 + 1;
  (yield* $1($15 + 148 | 0, $33, $23, $18, 0));
  $1_1 = $18 << 2;
  $45 = $18 >>> 0 > 1073741823 ? -1 : $1_1;
  $19 = FUNCTION_TABLE[HEAP32[290]]($45) | 0;
  $0 = HEAP32[$15 + 252 >> 2];
  HEAP32[($15 + 156 | 0) + ($0 << 2) >> 2] = $19;
  HEAP32[$15 + 252 >> 2] = $0 + 1;
  $39 = FUNCTION_TABLE[HEAP32[290]]($45) | 0;
  $0 = HEAP32[$15 + 252 >> 2];
  HEAP32[($15 + 156 | 0) + ($0 << 2) >> 2] = $39;
  HEAP32[$15 + 252 >> 2] = $0 + 1;
  $6 = $19;
  $29 = $52;
  $40 = $15 + 156 | 0;
  $3 = $18 + ($18 >>> 2 | 0) | 0;
  $2 = 1;
  while (1) {
   $0 = $2;
   $2 = $0 << 1;
   if ($0 >>> 0 < $3 >>> 0) {
    continue
   }
   break;
  };
  $3 = $0 << 2;
  $2 = FUNCTION_TABLE[HEAP32[290]]($0 >>> 0 > 1073741823 ? -1 : $3) | 0;
  $4 = HEAP32[$40 + 96 >> 2];
  HEAP32[$40 + 96 >> 2] = $4 + 1;
  HEAP32[($4 << 2) + $40 >> 2] = $2;
  $16 = $10($2, 255, $3);
  if ($18) {
   $29 = $29 >>> 2 | 0;
   $31 = $0 - 1 | 0;
   while (1) { if(--clock.n<0&&clock.up()) yield;
    $0 = $8_1;
    $0 = (Math_imul($29, $48 ? HEAP32[($0 << 2) + $48 >> 2] : $0) << 2) + $58 | 0;
    $2 = HEAP32[$0 + 4 >> 2];
    $2 = ($2 | 0) != -2147483648 ? $2 : 0;
    $3 = Math_imul($2 >>> 17 ^ $2, 19349663);
    $2 = HEAP32[$0 >> 2];
    $2 = ($2 | 0) != -2147483648 ? $2 : 0;
    $0 = HEAP32[$0 + 8 >> 2];
    $0 = ($0 | 0) != -2147483648 ? $0 : 0;
    $2 = $31 & ($3 ^ Math_imul($2 >>> 17 ^ $2, 73856093) ^ Math_imul($0 >>> 17 ^ $0, 83492791));
    $24 = $8_1 << 2;
    block57 : {
     block3 : {
      if ($48) {
       $3 = ($2 << 2) + $16 | 0;
       $0 = HEAP32[$3 >> 2];
       if (($0 | 0) == -1) {
        break block3
       }
       $37 = (Math_imul($29, HEAP32[$24 + $48 >> 2]) << 2) + $58 | 0;
       $13 = HEAPF32[$37 >> 2];
       $4 = 1;
       while (1) {
        $3 = $4;
        $4 = (Math_imul($29, HEAP32[($0 << 2) + $48 >> 2]) << 2) + $58 | 0;
        block4 : {
         if ($13 != HEAPF32[$4 >> 2]) {
          break block4
         }
         if (HEAPF32[$4 + 4 >> 2] != HEAPF32[$37 + 4 >> 2]) {
          break block4
         }
         if (HEAPF32[$4 + 8 >> 2] == HEAPF32[$37 + 8 >> 2]) {
          break block57
         }
        }
        $4 = $3 + 1 | 0;
        $2 = $31 & $2 + $3;
        $3 = ($2 << 2) + $16 | 0;
        $0 = HEAP32[$3 >> 2];
        if (($0 | 0) != -1) {
         continue
        }
        break;
       };
       break block3;
      }
      $3 = ($2 << 2) + $16 | 0;
      $0 = HEAP32[$3 >> 2];
      if (($0 | 0) == -1) {
       break block3
      }
      $37 = (Math_imul($8_1, $29) << 2) + $58 | 0;
      $13 = HEAPF32[$37 >> 2];
      $4 = 1;
      while (1) {
       $3 = $4;
       $4 = (Math_imul($0, $29) << 2) + $58 | 0;
       block6 : {
        if ($13 != HEAPF32[$4 >> 2]) {
         break block6
        }
        if (HEAPF32[$4 + 4 >> 2] != HEAPF32[$37 + 4 >> 2]) {
         break block6
        }
        if (HEAPF32[$4 + 8 >> 2] == HEAPF32[$37 + 8 >> 2]) {
         break block57
        }
       }
       $4 = $3 + 1 | 0;
       $2 = $31 & $2 + $3;
       $3 = ($2 << 2) + $16 | 0;
       $0 = HEAP32[$3 >> 2];
       if (($0 | 0) != -1) {
        continue
       }
       break;
      };
     }
     HEAP32[$3 >> 2] = $8_1;
     $0 = $8_1;
    }
    HEAP32[$6 + $24 >> 2] = $0;
    $8_1 = $8_1 + 1 | 0;
    if (($18 | 0) != ($8_1 | 0)) {
     continue
    }
    break;
   };
  }
  FUNCTION_TABLE[HEAP32[291]]($16);
  HEAP32[$40 + 96 >> 2] = HEAP32[$40 + 96 >> 2] - 1;
  block7 : {
   if (!$39) {
    break block7
   }
   if (!$18) {
    break block7
   }
   $0 = 0;
   $2 = $39;
   while (1) {
    HEAP32[$2 >> 2] = $0;
    $2 = $2 + 4 | 0;
    $0 = $0 + 1 | 0;
    if (($0 | 0) != ($18 | 0)) {
     continue
    }
    break;
   };
   $0 = 0;
   $2 = $39;
   while (1) {
    $3 = HEAP32[$6 >> 2];
    if (($0 | 0) != ($3 | 0)) {
     $3 = ($3 << 2) + $39 | 0;
     HEAP32[$2 >> 2] = HEAP32[$3 >> 2];
     HEAP32[$3 >> 2] = $0;
    }
    $2 = $2 + 4 | 0;
    $6 = $6 + 4 | 0;
    $0 = $0 + 1 | 0;
    if (($0 | 0) != ($18 | 0)) {
     continue
    }
    break;
   };
  }
  $29 = FUNCTION_TABLE[HEAP32[290]]($18) | 0;
  $0 = HEAP32[$15 + 252 >> 2];
  HEAP32[($15 + 156 | 0) + ($0 << 2) >> 2] = $29;
  HEAP32[$15 + 252 >> 2] = $0 + 1;
  $0 = FUNCTION_TABLE[HEAP32[290]]($45) | 0;
  $4 = HEAP32[$15 + 252 >> 2];
  HEAP32[($15 + 156 | 0) + ($4 << 2) >> 2] = $0;
  HEAP32[$15 + 252 >> 2] = $4 + 1;
  $4 = FUNCTION_TABLE[HEAP32[290]]($45) | 0;
  $24 = HEAP32[$15 + 252 >> 2];
  HEAP32[($15 + 156 | 0) + ($24 << 2) >> 2] = $4;
  HEAP32[$15 + 252 >> 2] = $24 + 1;
  $37 = $10($0, 255, $1_1);
  $40 = $10($4, 255, $1_1);
  block612 : {
   if (!$18) {
    break block612
   }
   $8_1 = $44 + 8 | 0;
   while (1) { if(--clock.n<0&&clock.up()) yield;
    $4 = $51;
    $51 = $4 + 1 | 0;
    $24 = HEAP32[($51 << 2) + $9 >> 2];
    $1_1 = $4 << 2;
    $0 = HEAP32[$1_1 + $9 >> 2];
    if (($24 | 0) != ($0 | 0)) {
     $2 = $24 - $0 | 0;
     $16 = ($0 << 3) + $44 | 0;
     $41 = $1_1 + $40 | 0;
     $32 = $1_1 + $37 | 0;
     $3 = 0;
     while (1) { if(--clock.n<0&&clock.up()) yield;
      $12_1 = HEAP32[($3 << 3) + $16 >> 2];
      block9 : {
       if (($12_1 | 0) == ($4 | 0)) {
        HEAP32[$32 >> 2] = $4;
        HEAP32[$41 >> 2] = $4;
        break block9;
       }
       $43 = $12_1 << 2;
       $1_1 = $43 + $9 | 0;
       $0 = HEAP32[$1_1 + 4 >> 2];
       $1_1 = HEAP32[$1_1 >> 2];
       block10 : {
        if (($0 | 0) == ($1_1 | 0)) {
         break block10
        }
        $24 = $1_1 << 3;
        if (($4 | 0) == HEAP32[$24 + $44 >> 2]) {
         break block9
        }
        $31 = $0 - $1_1 | 0;
        $6 = $0 + ($1_1 ^ -1) | 0;
        $0 = $8_1 + $24 | 0;
        $1_1 = 0;
        while (1) {
         if (($1_1 | 0) == ($6 | 0)) {
          break block10
         }
         $1_1 = $1_1 + 1 | 0;
         $24 = HEAP32[$0 >> 2];
         $0 = $0 + 8 | 0;
         if (($4 | 0) != ($24 | 0)) {
          continue
         }
         break;
        };
        if ($1_1 >>> 0 < $31 >>> 0) {
         break block9
        }
       }
       $1_1 = $40 + $43 | 0;
       HEAP32[$1_1 >> 2] = HEAP32[$1_1 >> 2] == -1 ? $4 : $12_1;
       HEAP32[$32 >> 2] = HEAP32[$32 >> 2] == -1 ? $12_1 : $4;
      }
      $3 = $3 + 1 | 0;
      if (($2 | 0) != ($3 | 0)) {
       continue
      }
      break;
     };
    }
    if (($18 | 0) != ($51 | 0)) {
     continue
    }
    break;
   };
   $0 = $19;
   $4 = $39;
   $24 = $40;
   $3 = $37;
   $1_1 = 0;
   while (1) {
    $12_1 = HEAP32[$0 >> 2];
    block14 : {
     if (($1_1 | 0) == ($12_1 | 0)) {
      $12_1 = HEAP32[$4 >> 2];
      if (($1_1 | 0) == ($12_1 | 0)) {
       $12_1 = HEAP32[$3 >> 2];
       block13 : {
        $6 = HEAP32[$24 >> 2];
        if (($6 | 0) != -1) {
         break block13
        }
        if (($12_1 | 0) != -1) {
         break block13
        }
        HEAP8[$1_1 + $29 | 0] = 0;
        break block14;
       }
       block15 : {
        if (($6 | 0) == -1) {
         break block15
        }
        if (($12_1 | 0) == -1) {
         break block15
        }
        if (($1_1 | 0) == ($6 | 0)) {
         break block15
        }
        if (HEAP32[($6 << 2) + $19 >> 2] != HEAP32[($12_1 << 2) + $19 >> 2]) {
         break block15
        }
        HEAP8[$1_1 + $29 | 0] = 2;
        break block14;
       }
       $32 = $1_1 + $29 | 0;
       block16 : {
        if (($1_1 | 0) == ($6 | 0)) {
         break block16
        }
        if (($1_1 | 0) == ($12_1 | 0)) {
         break block16
        }
        HEAP8[$32 | 0] = 1;
        break block14;
       }
       HEAP8[$32 | 0] = 4;
       break block14;
      }
      $6 = $12_1 << 2;
      if (($1_1 | 0) == HEAP32[$6 + $39 >> 2]) {
       block18 : {
        $32 = HEAP32[$24 >> 2];
        if (($32 | 0) == -1) {
         break block18
        }
        if (($1_1 | 0) == ($32 | 0)) {
         break block18
        }
        $2 = HEAP32[$3 >> 2];
        if (($2 | 0) == -1) {
         break block18
        }
        if (($1_1 | 0) == ($2 | 0)) {
         break block18
        }
        $16 = HEAP32[$6 + $40 >> 2];
        if (($16 | 0) == -1) {
         break block18
        }
        if (($12_1 | 0) == ($16 | 0)) {
         break block18
        }
        $6 = HEAP32[$6 + $37 >> 2];
        if (($6 | 0) == -1) {
         break block18
        }
        if (($6 | 0) == ($12_1 | 0)) {
         break block18
        }
        block19 : {
         $12_1 = HEAP32[($32 << 2) + $19 >> 2];
         if (($12_1 | 0) != HEAP32[($6 << 2) + $19 >> 2]) {
          break block19
         }
         $6 = HEAP32[($2 << 2) + $19 >> 2];
         if (($6 | 0) == ($12_1 | 0)) {
          break block19
         }
         if (HEAP32[($16 << 2) + $19 >> 2] != ($6 | 0)) {
          break block19
         }
         HEAP8[$1_1 + $29 | 0] = 2;
         break block14;
        }
        HEAP8[$1_1 + $29 | 0] = 4;
        break block14;
       }
       HEAP8[$1_1 + $29 | 0] = 4;
       break block14;
      }
      HEAP8[$1_1 + $29 | 0] = 4;
      break block14;
     }
     HEAP8[$1_1 + $29 | 0] = HEAPU8[$12_1 + $29 | 0];
    }
    $0 = $0 + 4 | 0;
    $4 = $4 + 4 | 0;
    $24 = $24 + 4 | 0;
    $3 = $3 + 4 | 0;
    $1_1 = $1_1 + 1 | 0;
    if (($1_1 | 0) != ($18 | 0)) {
     continue
    }
    break;
   };
   if ($55 & 32) {
    $41 = $44 + 8 | 0;
    while (1) { if(--clock.n<0&&clock.up()) yield;
     block22 : {
      block21 : {
       $1_1 = $25 + $29 | 0;
       $35 = HEAPU8[$1_1 | 0];
       switch ($35 - 2 | 0) {
       case 0:
       case 2:
        break block21;
       default:
        break block22;
       };
      }
      $56 = $1_1;
      block27 : {
       block25 : {
        $1_1 = HEAP32[($25 << 2) + $19 >> 2];
        if (($1_1 | 0) == ($25 | 0)) {
         $16 = 0;
         break block25;
        }
        $0 = HEAPU8[$1_1 + $29 | 0];
        break block27;
       }
       $1_1 = $25;
       while (1) { if(--clock.n<0&&clock.up()) yield;
        $8_1 = $1_1 << 2;
        $1_1 = $8_1 + $9 | 0;
        $0 = HEAP32[$1_1 + 4 >> 2];
        $1_1 = HEAP32[$1_1 >> 2];
        if (($0 | 0) != ($1_1 | 0)) {
         $51 = $0 - $1_1 | 0;
         $31 = ($1_1 << 3) + $44 | 0;
         $43 = $8_1 + $19 | 0;
         $32 = 0;
         while (1) { if(--clock.n<0&&clock.up()) yield;
          $6 = HEAP32[($32 << 3) + $31 >> 2];
          $1_1 = $6;
          block31 : {
           while (1) { if(--clock.n<0&&clock.up()) yield;
            block29 : {
             $12_1 = $1_1 << 2;
             $1_1 = $12_1 + $9 | 0;
             $0 = HEAP32[$1_1 + 4 >> 2];
             $1_1 = HEAP32[$1_1 >> 2];
             if (($0 | 0) == ($1_1 | 0)) {
              break block29
             }
             $3 = HEAP32[$43 >> 2];
             $4 = $1_1 << 3;
             $2 = 1;
             if (($3 | 0) == HEAP32[(HEAP32[$4 + $44 >> 2] << 2) + $19 >> 2]) {
              break block31
             }
             $2 = $0 - $1_1 | 0;
             $24 = $0 + ($1_1 ^ -1) | 0;
             $0 = $4 + $41 | 0;
             $1_1 = 0;
             while (1) {
              if (($1_1 | 0) == ($24 | 0)) {
               break block29
              }
              $1_1 = $1_1 + 1 | 0;
              $4 = HEAP32[$0 >> 2];
              $0 = $0 + 8 | 0;
              if (($3 | 0) != HEAP32[($4 << 2) + $19 >> 2]) {
               continue
              }
              break;
             };
             $2 = $1_1 >>> 0 < $2 >>> 0;
             break block31;
            }
            $1_1 = HEAP32[$12_1 + $39 >> 2];
            if (($6 | 0) != ($1_1 | 0)) {
             continue
            }
            break;
           };
           $2 = 0;
          }
          $16 = $2 ^ 1 | $16;
          $32 = $32 + 1 | 0;
          if (($51 | 0) != ($32 | 0)) {
           continue
          }
          break;
         };
        }
        $1_1 = HEAP32[$8_1 + $39 >> 2];
        if (($25 | 0) != ($1_1 | 0)) {
         continue
        }
        break;
       };
       $0 = $16 & 1 ? $35 : 3;
      }
      HEAP8[$56 | 0] = $0;
     }
     $25 = $25 + 1 | 0;
     if (($18 | 0) != ($25 | 0)) {
      continue
     }
     break;
    };
   }
   if (!($55 & 1)) {
    break block612
   }
   $1_1 = $29;
   $0 = $18;
   while (1) {
    if (HEAPU8[$1_1 | 0] == 1) {
     HEAP8[$1_1 | 0] = 4
    }
    $1_1 = $1_1 + 1 | 0;
    $0 = $0 - 1 | 0;
    if ($0) {
     continue
    }
    break;
   };
  }
  $8_1 = FUNCTION_TABLE[HEAP32[290]]($18 >>> 0 > 357913941 ? -1 : Math_imul($18, 12)) | 0;
  $1_1 = HEAP32[$15 + 252 >> 2];
  HEAP32[($15 + 156 | 0) + ($1_1 << 2) >> 2] = $8_1;
  HEAP32[$15 + 252 >> 2] = $1_1 + 1;
  HEAP32[$15 + 144 >> 2] = 0;
  HEAP32[$15 + 136 >> 2] = 0;
  HEAP32[$15 + 140 >> 2] = 0;
  $3 = $8_1;
  $1_1 = $58;
  $0 = $52;
  $9 = $48;
  $24 = $15 + 136 | 0;
  $25 = 0;
  $6 = global$0 - 32 | 0;
  HEAP32[$6 + 24 >> 2] = HEAP32[258];
  $2 = HEAP32[257];
  HEAP32[$6 + 16 >> 2] = HEAP32[256];
  HEAP32[$6 + 20 >> 2] = $2;
  HEAP32[$6 + 8 >> 2] = HEAP32[261];
  $2 = HEAP32[260];
  HEAP32[$6 >> 2] = HEAP32[259];
  HEAP32[$6 + 4 >> 2] = $2;
  $4 = $18;
  block : {
   if (!$4) {
    break block
   }
   $31 = $0 >>> 2 | 0;
   if (!$3) {
    if ($9) {
     while (1) { if(--clock.n<0&&clock.up()) yield;
      $2 = (Math_imul($31, HEAP32[($25 << 2) + $9 >> 2]) << 2) + $1_1 | 0;
      $0 = 0;
      while (1) {
       $16 = $0 + ($6 + 16 | 0) | 0;
       $13 = HEAPF32[$16 >> 2];
       $20 = HEAPF32[$0 + $2 >> 2];
       HEAPF32[$16 >> 2] = $13 > $20 ? $20 : $13;
       $16 = $0 + $6 | 0;
       $13 = HEAPF32[$16 >> 2];
       HEAPF32[$16 >> 2] = $13 < $20 ? $20 : $13;
       $0 = $0 + 4 | 0;
       if (($0 | 0) != 12) {
        continue
       }
       break;
      };
      $25 = $25 + 1 | 0;
      if (($4 | 0) != ($25 | 0)) {
       continue
      }
      break;
     };
     break block;
    }
    $25 = $31 << 2;
    $2 = 0;
    while (1) { if(--clock.n<0&&clock.up()) yield;
     $0 = 0;
     while (1) {
      $16 = $0 + ($6 + 16 | 0) | 0;
      $13 = HEAPF32[$16 >> 2];
      $20 = HEAPF32[$0 + $1_1 >> 2];
      HEAPF32[$16 >> 2] = $13 > $20 ? $20 : $13;
      $16 = $0 + $6 | 0;
      $13 = HEAPF32[$16 >> 2];
      HEAPF32[$16 >> 2] = $13 < $20 ? $20 : $13;
      $0 = $0 + 4 | 0;
      if (($0 | 0) != 12) {
       continue
      }
      break;
     };
     $1_1 = $1_1 + $25 | 0;
     $2 = $2 + 1 | 0;
     if (($4 | 0) != ($2 | 0)) {
      continue
     }
     break;
    };
    break block;
   }
   if ($9) {
    while (1) { if(--clock.n<0&&clock.up()) yield;
     $0 = Math_imul($25, 12) + $3 | 0;
     $2 = (Math_imul($31, HEAP32[($25 << 2) + $9 >> 2]) << 2) + $1_1 | 0;
     HEAPF32[$0 >> 2] = HEAPF32[$2 >> 2];
     HEAPF32[$0 + 4 >> 2] = HEAPF32[$2 + 4 >> 2];
     HEAPF32[$0 + 8 >> 2] = HEAPF32[$2 + 8 >> 2];
     $0 = 0;
     while (1) {
      $16 = $0 + ($6 + 16 | 0) | 0;
      $13 = HEAPF32[$16 >> 2];
      $20 = HEAPF32[$0 + $2 >> 2];
      HEAPF32[$16 >> 2] = $13 > $20 ? $20 : $13;
      $16 = $0 + $6 | 0;
      $13 = HEAPF32[$16 >> 2];
      HEAPF32[$16 >> 2] = $13 < $20 ? $20 : $13;
      $0 = $0 + 4 | 0;
      if (($0 | 0) != 12) {
       continue
      }
      break;
     };
     $25 = $25 + 1 | 0;
     if (($4 | 0) != ($25 | 0)) {
      continue
     }
     break;
    };
    break block;
   }
   $9 = $31 << 2;
   $2 = $1_1;
   while (1) { if(--clock.n<0&&clock.up()) yield;
    $0 = Math_imul($25, 12) + $3 | 0;
    $16 = (Math_imul($25, $31) << 2) + $1_1 | 0;
    HEAPF32[$0 >> 2] = HEAPF32[$16 >> 2];
    HEAPF32[$0 + 4 >> 2] = HEAPF32[$16 + 4 >> 2];
    HEAPF32[$0 + 8 >> 2] = HEAPF32[$16 + 8 >> 2];
    $0 = 0;
    while (1) {
     $16 = $0 + ($6 + 16 | 0) | 0;
     $13 = HEAPF32[$16 >> 2];
     $20 = HEAPF32[$0 + $2 >> 2];
     HEAPF32[$16 >> 2] = $13 > $20 ? $20 : $13;
     $16 = $0 + $6 | 0;
     $13 = HEAPF32[$16 >> 2];
     HEAPF32[$16 >> 2] = $13 < $20 ? $20 : $13;
     $0 = $0 + 4 | 0;
     if (($0 | 0) != 12) {
      continue
     }
     break;
    };
    $2 = $2 + $9 | 0;
    $25 = $25 + 1 | 0;
    if (($4 | 0) != ($25 | 0)) {
     continue
    }
    break;
   };
  }
  $13 = HEAPF32[$6 + 16 >> 2];
  $20 = Math_fround(HEAPF32[$6 >> 2] - $13);
  $20 = $20 < Math_fround(0.0) ? Math_fround(0.0) : $20;
  $11_1 = HEAPF32[$6 + 20 >> 2];
  $10_1 = Math_fround(HEAPF32[$6 + 4 >> 2] - $11_1);
  $20 = $10_1 < $20 ? $20 : $10_1;
  $10_1 = HEAPF32[$6 + 24 >> 2];
  $59 = Math_fround(HEAPF32[$6 + 8 >> 2] - $10_1);
  $59 = $20 > $59 ? $20 : $59;
  block423 : {
   if (!$3) {
    break block423
   }
   if (!$4) {
    break block423
   }
   $20 = $59 == Math_fround(0.0) ? Math_fround(0.0) : Math_fround(Math_fround(1.0) / $59);
   while (1) {
    HEAPF32[$3 >> 2] = $20 * Math_fround(HEAPF32[$3 >> 2] - $13);
    $6 = $3 + 4 | 0;
    HEAPF32[$6 >> 2] = $20 * Math_fround(HEAPF32[$6 >> 2] - $11_1);
    $6 = $3 + 8 | 0;
    HEAPF32[$6 >> 2] = $20 * Math_fround(HEAPF32[$6 >> 2] - $10_1);
    $3 = $3 + 12 | 0;
    $4 = $4 - 1 | 0;
    if ($4) {
     continue
    }
    break;
   };
  }
  if ($24) {
   HEAPF32[$24 + 8 >> 2] = $10_1;
   HEAPF32[$24 + 4 >> 2] = $11_1;
   HEAPF32[$24 >> 2] = $13;
  }
  $0 = Math_imul($18, 44);
  $1_1 = FUNCTION_TABLE[HEAP32[290]]($18 >>> 0 > 97612893 ? -1 : $0) | 0;
  $4 = HEAP32[$15 + 252 >> 2];
  HEAP32[($15 + 156 | 0) + ($4 << 2) >> 2] = $1_1;
  HEAP32[$15 + 252 >> 2] = $4 + 1;
  $32 = $10($1_1, 0, $0);
  if ($23) {
   $12_1 = 0;
   $0 = $33;
   while (1) {
    $9 = HEAP32[$0 + 4 >> 2];
    $1_1 = Math_imul($9, 12) + $8_1 | 0;
    $6 = HEAP32[$0 >> 2];
    $4 = Math_imul($6, 12) + $8_1 | 0;
    $30 = HEAPF32[$4 >> 2];
    $10_1 = Math_fround(HEAPF32[$1_1 >> 2] - $30);
    $2 = HEAP32[$0 + 8 >> 2];
    $3 = Math_imul($2, 12) + $8_1 | 0;
    $36 = HEAPF32[$4 + 4 >> 2];
    $11_1 = Math_fround(HEAPF32[$3 + 4 >> 2] - $36);
    $14 = Math_fround(HEAPF32[$3 >> 2] - $30);
    $26 = Math_fround(HEAPF32[$1_1 + 4 >> 2] - $36);
    $28 = Math_fround(Math_fround($10_1 * $11_1) - Math_fround($14 * $26));
    $17 = $28;
    $34 = HEAPF32[$4 + 8 >> 2];
    $22 = Math_fround(HEAPF32[$1_1 + 8 >> 2] - $34);
    $27 = Math_fround(HEAPF32[$3 + 8 >> 2] - $34);
    $21 = Math_fround(Math_fround($22 * $14) - Math_fround($27 * $10_1));
    $14 = $21;
    $26 = Math_fround(Math_fround($26 * $27) - Math_fround($11_1 * $22));
    $10_1 = $26;
    $22 = Math_fround(Math_sqrt(Math_fround(Math_fround($17 * $17) + Math_fround(Math_fround($10_1 * $10_1) + Math_fround($14 * $14)))));
    if ($22 > Math_fround(0.0)) {
     $14 = Math_fround($14 / $22);
     $10_1 = Math_fround($10_1 / $22);
     $17 = Math_fround($17 / $22);
    }
    $1_1 = Math_imul(HEAP32[($6 << 2) + $19 >> 2], 44) + $32 | 0;
    $11_1 = Math_fround(Math_sqrt($22));
    $38 = Math_fround($10_1 * Math_fround($11_1 * $10_1));
    HEAPF32[$1_1 >> 2] = $38 + HEAPF32[$1_1 >> 2];
    $20 = Math_fround($11_1 * $14);
    $13 = Math_fround($14 * $20);
    HEAPF32[$1_1 + 4 >> 2] = $13 + HEAPF32[$1_1 + 4 >> 2];
    $27 = Math_fround($11_1 * $17);
    $42 = Math_fround($17 * $27);
    HEAPF32[$1_1 + 8 >> 2] = $42 + HEAPF32[$1_1 + 8 >> 2];
    $20 = Math_fround($20 * $10_1);
    HEAPF32[$1_1 + 12 >> 2] = $20 + HEAPF32[$1_1 + 12 >> 2];
    $49 = Math_fround($27 * $10_1);
    HEAPF32[$1_1 + 16 >> 2] = $49 + HEAPF32[$1_1 + 16 >> 2];
    $50 = Math_fround($27 * $14);
    HEAPF32[$1_1 + 20 >> 2] = $50 + HEAPF32[$1_1 + 20 >> 2];
    $46 = Math_fround(-Math_fround(Math_fround($17 * $34) + Math_fround(Math_fround($10_1 * $30) + Math_fround($36 * $14))));
    $27 = Math_fround($11_1 * $46);
    $10_1 = Math_fround($10_1 * $27);
    HEAPF32[$1_1 + 24 >> 2] = $10_1 + HEAPF32[$1_1 + 24 >> 2];
    $14 = Math_fround($14 * $27);
    HEAPF32[$1_1 + 28 >> 2] = $14 + HEAPF32[$1_1 + 28 >> 2];
    $17 = Math_fround($17 * $27);
    HEAPF32[$1_1 + 32 >> 2] = $17 + HEAPF32[$1_1 + 32 >> 2];
    $27 = Math_fround($27 * $46);
    HEAPF32[$1_1 + 36 >> 2] = $27 + HEAPF32[$1_1 + 36 >> 2];
    HEAPF32[$1_1 + 40 >> 2] = $11_1 + HEAPF32[$1_1 + 40 >> 2];
    $1_1 = Math_imul(HEAP32[($9 << 2) + $19 >> 2], 44) + $32 | 0;
    HEAPF32[$1_1 >> 2] = $38 + HEAPF32[$1_1 >> 2];
    HEAPF32[$1_1 + 4 >> 2] = $13 + HEAPF32[$1_1 + 4 >> 2];
    HEAPF32[$1_1 + 8 >> 2] = $42 + HEAPF32[$1_1 + 8 >> 2];
    HEAPF32[$1_1 + 12 >> 2] = $20 + HEAPF32[$1_1 + 12 >> 2];
    HEAPF32[$1_1 + 16 >> 2] = $49 + HEAPF32[$1_1 + 16 >> 2];
    HEAPF32[$1_1 + 20 >> 2] = $50 + HEAPF32[$1_1 + 20 >> 2];
    HEAPF32[$1_1 + 24 >> 2] = $10_1 + HEAPF32[$1_1 + 24 >> 2];
    HEAPF32[$1_1 + 28 >> 2] = $14 + HEAPF32[$1_1 + 28 >> 2];
    HEAPF32[$1_1 + 32 >> 2] = $17 + HEAPF32[$1_1 + 32 >> 2];
    HEAPF32[$1_1 + 36 >> 2] = $27 + HEAPF32[$1_1 + 36 >> 2];
    HEAPF32[$1_1 + 40 >> 2] = $11_1 + HEAPF32[$1_1 + 40 >> 2];
    $1_1 = Math_imul(HEAP32[($2 << 2) + $19 >> 2], 44) + $32 | 0;
    HEAPF32[$1_1 >> 2] = $38 + HEAPF32[$1_1 >> 2];
    HEAPF32[$1_1 + 4 >> 2] = $13 + HEAPF32[$1_1 + 4 >> 2];
    HEAPF32[$1_1 + 8 >> 2] = $42 + HEAPF32[$1_1 + 8 >> 2];
    HEAPF32[$1_1 + 12 >> 2] = $20 + HEAPF32[$1_1 + 12 >> 2];
    HEAPF32[$1_1 + 16 >> 2] = $49 + HEAPF32[$1_1 + 16 >> 2];
    HEAPF32[$1_1 + 20 >> 2] = $50 + HEAPF32[$1_1 + 20 >> 2];
    HEAPF32[$1_1 + 24 >> 2] = $10_1 + HEAPF32[$1_1 + 24 >> 2];
    HEAPF32[$1_1 + 28 >> 2] = $14 + HEAPF32[$1_1 + 28 >> 2];
    HEAPF32[$1_1 + 32 >> 2] = $17 + HEAPF32[$1_1 + 32 >> 2];
    HEAPF32[$1_1 + 36 >> 2] = $27 + HEAPF32[$1_1 + 36 >> 2];
    HEAPF32[$1_1 + 40 >> 2] = $11_1 + HEAPF32[$1_1 + 40 >> 2];
    $0 = $0 + 12 | 0;
    $12_1 = $12_1 + 3 | 0;
    if ($23 >>> 0 > $12_1 >>> 0) {
     continue
    }
    break;
   };
  }
  if ($18) {
   $26 = $55 & 16 ? Math_fround(.10000000149011612) : Math_fround(1.0000000116860974e-07);
   $4 = 0;
   $3 = $19;
   $0 = $8_1;
   $1_1 = $32;
   while (1) {
    if (($4 | 0) == HEAP32[$3 >> 2]) {
     $12_1 = $1_1 + 12 | 0;
     HEAPF32[$12_1 >> 2] = HEAPF32[$12_1 >> 2] + Math_fround(0.0);
     $12_1 = $1_1 + 16 | 0;
     HEAPF32[$12_1 >> 2] = HEAPF32[$12_1 >> 2] + Math_fround(0.0);
     $12_1 = $1_1 + 20 | 0;
     HEAPF32[$12_1 >> 2] = HEAPF32[$12_1 >> 2] + Math_fround(0.0);
     $12_1 = $1_1 + 40 | 0;
     $28 = HEAPF32[$12_1 >> 2];
     $10_1 = Math_fround($26 * $28);
     HEAPF32[$1_1 >> 2] = $10_1 + HEAPF32[$1_1 >> 2];
     $9 = $1_1 + 4 | 0;
     HEAPF32[$9 >> 2] = $10_1 + HEAPF32[$9 >> 2];
     $9 = $1_1 + 8 | 0;
     HEAPF32[$9 >> 2] = $10_1 + HEAPF32[$9 >> 2];
     $9 = $1_1 + 24 | 0;
     $14 = HEAPF32[$0 >> 2];
     HEAPF32[$9 >> 2] = HEAPF32[$9 >> 2] - Math_fround($14 * $10_1);
     $11_1 = HEAPF32[$0 + 8 >> 2];
     $9 = $1_1 + 28 | 0;
     $17 = HEAPF32[$0 + 4 >> 2];
     HEAPF32[$9 >> 2] = HEAPF32[$9 >> 2] - Math_fround($10_1 * $17);
     $9 = $1_1 + 32 | 0;
     HEAPF32[$9 >> 2] = HEAPF32[$9 >> 2] - Math_fround($10_1 * $11_1);
     $9 = $1_1 + 36 | 0;
     $21 = HEAPF32[$9 >> 2];
     HEAPF32[$12_1 >> 2] = $28 + $10_1;
     HEAPF32[$9 >> 2] = $21 + Math_fround($10_1 * Math_fround(Math_fround($11_1 * $11_1) + Math_fround(Math_fround($14 * $14) + Math_fround($17 * $17))));
    }
    $3 = $3 + 4 | 0;
    $0 = $0 + 12 | 0;
    $1_1 = $1_1 + 44 | 0;
    $4 = $4 + 1 | 0;
    if (($4 | 0) != ($18 | 0)) {
     continue
    }
    break;
   };
  }
  if ($23) {
   $2 = 0;
   $6 = $33;
   while (1) { if(--clock.n<0&&clock.up()) yield;
    $9 = ($2 << 2) + $33 | 0;
    $0 = 0;
    while (1) {
     $4 = HEAP32[(HEAP32[$0 + 1056 >> 2] << 2) + $9 >> 2];
     $1_1 = HEAPU8[$4 + $29 | 0];
     $3 = HEAP32[$0 + $6 >> 2];
     $12_1 = HEAPU8[$3 + $29 | 0];
     block53 : {
      if (($12_1 - 3 & 255) >>> 0 <= 253) {
       if (($1_1 - 3 & 255) >>> 0 < 254) {
        break block53
       }
      }
      if (($12_1 - 1 & 255) >>> 0 <= 1) {
       if (($4 | 0) != HEAP32[($3 << 2) + $37 >> 2]) {
        break block53
       }
      }
      if (($1_1 - 1 & 255) >>> 0 <= 1) {
       if (($3 | 0) != HEAP32[($4 << 2) + $40 >> 2]) {
        break block53
       }
      }
      $42 = ($12_1 & 255) == 1 ? Math_fround(10.0) : ($1_1 & 255) == 1 ? Math_fround(10.0) : Math_fround(.5);
      $1_1 = Math_imul($4, 12) + $8_1 | 0;
      $12_1 = Math_imul($3, 12) + $8_1 | 0;
      $22 = HEAPF32[$12_1 + 8 >> 2];
      $17 = Math_fround(HEAPF32[$1_1 + 8 >> 2] - $22);
      $20 = Math_fround(-$17);
      $27 = HEAPF32[$12_1 + 4 >> 2];
      $28 = Math_fround(HEAPF32[$1_1 + 4 >> 2] - $27);
      $49 = Math_fround(-$28);
      $30 = HEAPF32[$12_1 >> 2];
      $21 = Math_fround(HEAPF32[$1_1 >> 2] - $30);
      $50 = Math_fround(-$21);
      $1_1 = Math_imul(HEAP32[(HEAP32[$0 + 1060 >> 2] << 2) + $9 >> 2], 12) + $8_1 | 0;
      $36 = Math_fround(HEAPF32[$1_1 + 8 >> 2] - $22);
      $26 = Math_fround(Math_fround($17 * $17) + Math_fround(Math_fround($21 * $21) + Math_fround($28 * $28)));
      $34 = Math_fround(HEAPF32[$1_1 >> 2] - $30);
      $38 = Math_fround(HEAPF32[$1_1 + 4 >> 2] - $27);
      $11_1 = Math_fround(Math_fround($36 * $17) + Math_fround(Math_fround($34 * $21) + Math_fround($28 * $38)));
      $14 = Math_fround(Math_fround($36 * $26) - Math_fround($11_1 * $17));
      $10_1 = Math_fround(Math_fround($34 * $26) - Math_fround($11_1 * $21));
      $11_1 = Math_fround(Math_fround($38 * $26) - Math_fround($11_1 * $28));
      $13 = Math_fround(Math_sqrt(Math_fround(Math_fround($14 * $14) + Math_fround(Math_fround($10_1 * $10_1) + Math_fround($11_1 * $11_1)))));
      if ($13 > Math_fround(0.0)) {
       $11_1 = Math_fround($11_1 / $13);
       $10_1 = Math_fround($10_1 / $13);
       $14 = Math_fround($14 / $13);
      }
      $26 = Math_fround($42 * Math_fround(Math_sqrt($26)));
      $46 = Math_fround(-Math_fround(Math_fround($14 * $22) + Math_fround(Math_fround($10_1 * $30) + Math_fround($27 * $11_1))));
      $13 = Math_fround($26 * $46);
      $46 = Math_fround($13 * $46);
      $62 = Math_fround($14 * $13);
      $54 = Math_fround($11_1 * $13);
      $60 = Math_fround($10_1 * $13);
      $13 = Math_fround($26 * $14);
      $66 = Math_fround($13 * $11_1);
      $67 = Math_fround($13 * $10_1);
      $57 = Math_fround($26 * $11_1);
      $63 = Math_fround($57 * $10_1);
      $13 = Math_fround($14 * $13);
      $57 = Math_fround($11_1 * $57);
      $1_1 = Math_imul(HEAP32[($3 << 2) + $19 >> 2], 44) + $32 | 0;
      $64 = HEAPF32[$1_1 >> 2];
      $65 = Math_fround($10_1 * Math_fround($26 * $10_1));
      $14 = Math_fround(Math_fround($21 * $38) + Math_fround($34 * $49));
      $10_1 = Math_fround(Math_fround($28 * $36) + Math_fround($38 * $20));
      $11_1 = Math_fround(Math_fround($17 * $34) + Math_fround($36 * $50));
      $17 = Math_fround(Math_sqrt(Math_fround(Math_fround($14 * $14) + Math_fround(Math_fround($10_1 * $10_1) + Math_fround($11_1 * $11_1)))));
      if ($17 > Math_fround(0.0)) {
       $11_1 = Math_fround($11_1 / $17);
       $10_1 = Math_fround($10_1 / $17);
       $14 = Math_fround($14 / $17);
      }
      $17 = Math_fround($42 * Math_fround(Math_sqrt($17)));
      $21 = Math_fround($65 + Math_fround($10_1 * Math_fround($17 * $10_1)));
      HEAPF32[$1_1 >> 2] = $64 + $21;
      $36 = Math_fround($17 * $11_1);
      $34 = Math_fround($57 + Math_fround($11_1 * $36));
      HEAPF32[$1_1 + 4 >> 2] = $34 + HEAPF32[$1_1 + 4 >> 2];
      $28 = Math_fround($17 * $14);
      $38 = Math_fround($13 + Math_fround($14 * $28));
      HEAPF32[$1_1 + 8 >> 2] = $38 + HEAPF32[$1_1 + 8 >> 2];
      $36 = Math_fround($63 + Math_fround($36 * $10_1));
      HEAPF32[$1_1 + 12 >> 2] = $36 + HEAPF32[$1_1 + 12 >> 2];
      $13 = Math_fround($67 + Math_fround($28 * $10_1));
      HEAPF32[$1_1 + 16 >> 2] = $13 + HEAPF32[$1_1 + 16 >> 2];
      $28 = Math_fround($66 + Math_fround($28 * $11_1));
      HEAPF32[$1_1 + 20 >> 2] = $28 + HEAPF32[$1_1 + 20 >> 2];
      $22 = Math_fround(Math_fround($14 * $22) + Math_fround(Math_fround($10_1 * $30) + Math_fround($27 * $11_1)));
      $17 = Math_fround($17 * Math_fround(-$22));
      $10_1 = Math_fround($60 + Math_fround($10_1 * $17));
      HEAPF32[$1_1 + 24 >> 2] = $10_1 + HEAPF32[$1_1 + 24 >> 2];
      $11_1 = Math_fround($54 + Math_fround($11_1 * $17));
      HEAPF32[$1_1 + 28 >> 2] = $11_1 + HEAPF32[$1_1 + 28 >> 2];
      $14 = Math_fround($62 + Math_fround($14 * $17));
      HEAPF32[$1_1 + 32 >> 2] = $14 + HEAPF32[$1_1 + 32 >> 2];
      $17 = Math_fround($46 - Math_fround($22 * $17));
      HEAPF32[$1_1 + 36 >> 2] = $17 + HEAPF32[$1_1 + 36 >> 2];
      $26 = Math_fround($26 + Math_fround(0.0));
      HEAPF32[$1_1 + 40 >> 2] = $26 + HEAPF32[$1_1 + 40 >> 2];
      $1_1 = Math_imul(HEAP32[($4 << 2) + $19 >> 2], 44) + $32 | 0;
      HEAPF32[$1_1 >> 2] = $21 + HEAPF32[$1_1 >> 2];
      HEAPF32[$1_1 + 4 >> 2] = $34 + HEAPF32[$1_1 + 4 >> 2];
      HEAPF32[$1_1 + 8 >> 2] = $38 + HEAPF32[$1_1 + 8 >> 2];
      HEAPF32[$1_1 + 12 >> 2] = $36 + HEAPF32[$1_1 + 12 >> 2];
      HEAPF32[$1_1 + 16 >> 2] = $13 + HEAPF32[$1_1 + 16 >> 2];
      HEAPF32[$1_1 + 20 >> 2] = $28 + HEAPF32[$1_1 + 20 >> 2];
      HEAPF32[$1_1 + 24 >> 2] = $10_1 + HEAPF32[$1_1 + 24 >> 2];
      HEAPF32[$1_1 + 28 >> 2] = $11_1 + HEAPF32[$1_1 + 28 >> 2];
      HEAPF32[$1_1 + 32 >> 2] = $14 + HEAPF32[$1_1 + 32 >> 2];
      HEAPF32[$1_1 + 36 >> 2] = $17 + HEAPF32[$1_1 + 36 >> 2];
      HEAPF32[$1_1 + 40 >> 2] = $26 + HEAPF32[$1_1 + 40 >> 2];
     }
     $0 = $0 + 4 | 0;
     if (($0 | 0) != 12) {
      continue
     }
     break;
    };
    $6 = $6 + 12 | 0;
    $2 = $2 + 3 | 0;
    if ($23 >>> 0 > $2 >>> 0) {
     continue
    }
    break;
   };
  }
  $4 = 0;
  $72 = $55 & 8;
  block59 : {
   if (!$72) {
    $30 = Math_fround(0.0);
    break block59;
   }
   $47 = FUNCTION_TABLE[HEAP32[290]]($45) | 0;
   $1_1 = HEAP32[$15 + 252 >> 2];
   HEAP32[($15 + 156 | 0) + ($1_1 << 2) >> 2] = $47;
   HEAP32[$15 + 252 >> 2] = $1_1 + 1;
   $6 = $19;
   $0 = 0;
   $16 = 0;
   if ($18) {
    $1_1 = $47;
    while (1) {
     HEAP32[$1_1 >> 2] = $0;
     $1_1 = $1_1 + 4 | 0;
     $0 = $0 + 1 | 0;
     if (($0 | 0) != ($18 | 0)) {
      continue
     }
     break;
    };
   }
   if ($23) {
    while (1) { if(--clock.n<0&&clock.up()) yield;
     $25 = ($16 << 2) + $33 | 0;
     $9 = 0;
     while (1) { if(--clock.n<0&&clock.up()) yield;
      $0 = $9 << 2;
      $1_1 = HEAP32[(HEAP32[(HEAP32[$0 + 1056 >> 2] << 2) + $25 >> 2] << 2) + $6 >> 2];
      $2 = HEAP32[(HEAP32[$0 + $25 >> 2] << 2) + $6 >> 2];
      $3 = ($2 << 2) + $47 | 0;
      $0 = HEAP32[$3 >> 2];
      if (($0 | 0) != ($2 | 0)) {
       while (1) {
        $2 = $0;
        $5 = ($0 << 2) + $47 | 0;
        $0 = HEAP32[$5 >> 2];
        HEAP32[$3 >> 2] = $0;
        $3 = $5;
        if (($0 | 0) != ($2 | 0)) {
         continue
        }
        break;
       }
      }
      $3 = ($1_1 << 2) + $47 | 0;
      $0 = HEAP32[$3 >> 2];
      if (($0 | 0) != ($1_1 | 0)) {
       while (1) {
        $1_1 = $0;
        $5 = ($1_1 << 2) + $47 | 0;
        $0 = HEAP32[$5 >> 2];
        HEAP32[$3 >> 2] = $0;
        $3 = $5;
        if (($0 | 0) != ($1_1 | 0)) {
         continue
        }
        break;
       }
      }
      if (($1_1 | 0) != ($2 | 0)) {
       HEAP32[(($1_1 >>> 0 < $2 >>> 0 ? $2 : $1_1) << 2) + $47 >> 2] = $1_1 >>> 0 > $2 >>> 0 ? $2 : $1_1
      }
      $9 = $9 + 1 | 0;
      if (($9 | 0) != 3) {
       continue
      }
      break;
     };
     $16 = $16 + 3 | 0;
     if ($23 >>> 0 > $16 >>> 0) {
      continue
     }
     break;
    }
   }
   $3 = 0;
   __inlined_func$4$3 : {
    if (!$18) {
     break __inlined_func$4$3
    }
    $5 = 0;
    while (1) { if(--clock.n<0&&clock.up()) yield;
     $0 = $5 << 2;
     if (HEAP32[$0 + $6 >> 2] == ($5 | 0)) {
      $9 = $0 + $47 | 0;
      $0 = HEAP32[$9 >> 2];
      $1_1 = $5;
      if (($0 | 0) != ($1_1 | 0)) {
       $2 = $9;
       while (1) {
        $1_1 = $0;
        $3 = ($1_1 << 2) + $47 | 0;
        $0 = HEAP32[$3 >> 2];
        HEAP32[$2 >> 2] = $0;
        $2 = $3;
        if (($0 | 0) != ($1_1 | 0)) {
         continue
        }
        break;
       };
      }
      HEAP32[$9 >> 2] = $1_1;
     }
     $5 = $5 + 1 | 0;
     if (($18 | 0) != ($5 | 0)) {
      continue
     }
     break;
    };
    $0 = 0;
    $1_1 = $47;
    $3 = 0;
    while (1) {
     $2 = HEAP32[$6 >> 2];
     block1042 : {
      if (($0 | 0) == ($2 | 0)) {
       $2 = HEAP32[$1_1 >> 2];
       if (($0 | 0) == ($2 | 0)) {
        HEAP32[$1_1 >> 2] = $3;
        $3 = $3 + 1 | 0;
        break block1042;
       }
       HEAP32[$1_1 >> 2] = HEAP32[($2 << 2) + $47 >> 2];
       break block1042;
      }
      HEAP32[$1_1 >> 2] = HEAP32[($2 << 2) + $47 >> 2];
     }
     $1_1 = $1_1 + 4 | 0;
     $6 = $6 + 4 | 0;
     $0 = $0 + 1 | 0;
     if (($0 | 0) != ($18 | 0)) {
      continue
     }
     break;
    };
   }
   $5 = FUNCTION_TABLE[HEAP32[290]]($3 & 805306368 ? -1 : $3 << 4) | 0;
   $1_1 = HEAP32[$15 + 252 >> 2];
   HEAP32[($15 + 156 | 0) + ($1_1 << 2) >> 2] = $5;
   HEAP32[$15 + 252 >> 2] = $1_1 + 1;
   $25 = $47;
   $6 = $8_1;
   $31 = $18;
   $12_1 = $5;
   $0 = $3;
   $16 = $10($12_1, 0, $0 << 4);
   if ($18) {
    $9 = $25;
    $1_1 = $6;
    $24 = $18;
    while (1) {
     $13 = HEAPF32[$1_1 + 8 >> 2];
     $20 = HEAPF32[$1_1 + 4 >> 2];
     $2 = (HEAP32[$9 >> 2] << 4) + $16 | 0;
     HEAPF32[$2 >> 2] = HEAPF32[$1_1 >> 2] + HEAPF32[$2 >> 2];
     $35 = $2 + 4 | 0;
     HEAPF32[$35 >> 2] = $20 + HEAPF32[$35 >> 2];
     $35 = $2 + 8 | 0;
     HEAPF32[$35 >> 2] = $13 + HEAPF32[$35 >> 2];
     $2 = $2 + 12 | 0;
     HEAPF32[$2 >> 2] = HEAPF32[$2 >> 2] + Math_fround(1.0);
     $9 = $9 + 4 | 0;
     $1_1 = $1_1 + 12 | 0;
     $24 = $24 - 1 | 0;
     if ($24) {
      continue
     }
     break;
    };
   }
   if ($0) {
    $1_1 = $16;
    $2 = $0;
    while (1) {
     $9 = $1_1 + 12 | 0;
     $13 = HEAPF32[$9 >> 2];
     HEAP32[$9 >> 2] = 0;
     $13 = $13 == Math_fround(0.0) ? Math_fround(0.0) : Math_fround(Math_fround(1.0) / $13);
     HEAPF32[$1_1 >> 2] = HEAPF32[$1_1 >> 2] * $13;
     $9 = $1_1 + 4 | 0;
     HEAPF32[$9 >> 2] = $13 * HEAPF32[$9 >> 2];
     $9 = $1_1 + 8 | 0;
     HEAPF32[$9 >> 2] = $13 * HEAPF32[$9 >> 2];
     $1_1 = $1_1 + 16 | 0;
     $2 = $2 - 1 | 0;
     if ($2) {
      continue
     }
     break;
    };
   }
   if ($31) {
    while (1) {
     $1_1 = (HEAP32[$25 >> 2] << 4) + $16 | 0;
     $2 = $1_1 + 12 | 0;
     $13 = Math_fround(HEAPF32[$6 + 8 >> 2] - HEAPF32[$1_1 + 8 >> 2]);
     $10_1 = Math_fround($13 * $13);
     $13 = Math_fround(HEAPF32[$6 >> 2] - HEAPF32[$1_1 >> 2]);
     $14 = Math_fround($13 * $13);
     $13 = Math_fround(HEAPF32[$6 + 4 >> 2] - HEAPF32[$1_1 + 4 >> 2]);
     $13 = Math_fround($10_1 + Math_fround($14 + Math_fround($13 * $13)));
     $20 = HEAPF32[$2 >> 2];
     HEAPF32[$2 >> 2] = $13 > $20 ? $13 : $20;
     $25 = $25 + 4 | 0;
     $6 = $6 + 12 | 0;
     $31 = $31 - 1 | 0;
     if ($31) {
      continue
     }
     break;
    }
   }
   if ($0) {
    $1_1 = $16 + 12 | 0;
    while (1) {
     HEAPF32[$12_1 >> 2] = HEAPF32[$1_1 >> 2];
     $1_1 = $1_1 + 16 | 0;
     $12_1 = $12_1 + 4 | 0;
     $0 = $0 - 1 | 0;
     if ($0) {
      continue
     }
     break;
    };
   }
   $30 = Math_fround(3402823466385288598117041.0e14);
   if (!$3) {
    break block59
   }
   $1_1 = $5;
   $0 = $3;
   while (1) {
    $10_1 = HEAPF32[$1_1 >> 2];
    $30 = $10_1 < $30 ? $10_1 : $30;
    $1_1 = $1_1 + 4 | 0;
    $0 = $0 - 1 | 0;
    if ($0) {
     continue
    }
    break;
   };
   $81 = $3;
  }
  $68 = HEAP32[$15 + 148 >> 2];
  if ($18) {
   $1_1 = $68 + 4 | 0;
   $3 = HEAP32[$68 >> 2];
   $0 = $29;
   $12_1 = $18;
   while (1) {
    $9 = HEAP32[$1_1 >> 2];
    $4 = $4 + (HEAPU8[$0 | 0] & 253 ? 0 : $9 - $3 | 0) | 0;
    $0 = $0 + 1 | 0;
    $1_1 = $1_1 + 4 | 0;
    $3 = $9;
    $12_1 = $12_1 - 1 | 0;
    if ($12_1) {
     continue
    }
    break;
   };
   $0 = $4 >>> 1 | 0;
  } else {
   $0 = 0
  }
  $56 = ($23 - $0 | 0) + 3 | 0;
  $61 = FUNCTION_TABLE[HEAP32[290]]($56 >>> 0 > 357913941 ? -1 : Math_imul($56, 12)) | 0;
  $1_1 = HEAP32[$15 + 252 >> 2];
  HEAP32[($15 + 156 | 0) + ($1_1 << 2) >> 2] = $61;
  HEAP32[$15 + 252 >> 2] = $1_1 + 1;
  $69 = FUNCTION_TABLE[HEAP32[290]]($56 >>> 0 > 1073741823 ? -1 : $56 << 2) | 0;
  $1_1 = HEAP32[$15 + 252 >> 2];
  HEAP32[($15 + 156 | 0) + ($1_1 << 2) >> 2] = $69;
  HEAP32[$15 + 252 >> 2] = $1_1 + 1;
  $35 = FUNCTION_TABLE[HEAP32[290]]($45) | 0;
  $1_1 = HEAP32[$15 + 252 >> 2];
  HEAP32[($15 + 156 | 0) + ($1_1 << 2) >> 2] = $35;
  HEAP32[$15 + 252 >> 2] = $1_1 + 1;
  $73 = FUNCTION_TABLE[HEAP32[290]]($18) | 0;
  $1_1 = HEAP32[$15 + 252 >> 2];
  HEAP32[($15 + 156 | 0) + ($1_1 << 2) >> 2] = $73;
  HEAP32[$15 + 252 >> 2] = $1_1 + 1;
  $62 = $55 & 4 ? $59 : Math_fround(1.0);
  $42 = Math_fround(Math_fround($7_1 * $7_1) / Math_fround($62 * $62));
  $20 = Math_fround(0.0);
  block61 : {
   if ($23 >>> 0 <= $53 >>> 0) {
    break block61
   }
   if ($56 >>> 0 >= 3) {
    $88 = HEAP32[$15 + 152 >> 2];
    $24 = $61 + 8 | 0;
    while (1) { if(--clock.n<0&&clock.up()) yield;
     (yield* $1($15 + 148 | 0, $33, $23, $18, $19));
     $16 = $33;
     $25 = 0;
     $45 = 0;
     while (1) { if(--clock.n<0&&clock.up()) yield;
      $43 = ($45 << 2) + $33 | 0;
      $1_1 = 0;
      while (1) {
       $4 = HEAP32[$1_1 + $16 >> 2];
       $2 = $4 << 2;
       $3 = HEAP32[$2 + $19 >> 2];
       $0 = HEAP32[(HEAP32[$1_1 + 1072 >> 2] << 2) + $43 >> 2];
       $44 = $0 << 2;
       $12_1 = HEAP32[$44 + $19 >> 2];
       block63 : {
        if (($3 | 0) == ($12_1 | 0)) {
         break block63
        }
        $9 = HEAPU8[$4 + $29 | 0];
        $6 = HEAPU8[$0 + $29 | 0];
        $51 = HEAPU8[($9 + Math_imul($6, 5) | 0) + 1088 | 0];
        $41 = $6 + Math_imul($9, 5) | 0;
        $31 = HEAPU8[$41 + 1088 | 0];
        if (!($51 | $31)) {
         break block63
        }
        if (HEAPU8[$41 + 1120 | 0] ? $3 >>> 0 < $12_1 >>> 0 : 0) {
         break block63
        }
        block65 : {
         if (($9 - 1 & 255) >>> 0 > 1) {
          break block65
         }
         if (!$6) {
          break block65
         }
         if (($0 | 0) != HEAP32[$2 + $37 >> 2]) {
          break block63
         }
        }
        block66 : {
         if (!$9) {
          break block66
         }
         if (($6 - 1 & 255) >>> 0 > 1) {
          break block66
         }
         if (($4 | 0) != HEAP32[$40 + $44 >> 2]) {
          break block63
         }
        }
        $3 = Math_imul($25, 12) + $61 | 0;
        $12_1 = $31 & 255;
        HEAP32[$3 + 4 >> 2] = $12_1 ? $0 : $4;
        HEAP32[$3 >> 2] = $12_1 ? $4 : $0;
        HEAP32[$3 + 8 >> 2] = ($12_1 & $51) != 0;
        $25 = $25 + 1 | 0;
       }
       $1_1 = $1_1 + 4 | 0;
       if (($1_1 | 0) != 12) {
        continue
       }
       break;
      };
      $45 = $45 + 3 | 0;
      if ($45 >>> 0 < $23 >>> 0) {
       $16 = $16 + 12 | 0;
       if ($56 >>> 0 >= $25 + 3 >>> 0) {
        continue
       }
      }
      break;
     };
     if (!$25) {
      break block61
     }
     $41 = 0;
     while (1) {
      $2 = Math_imul($41, 12) + $61 | 0;
      $12_1 = HEAP32[$2 >> 2];
      $1_1 = Math_imul(HEAP32[($12_1 << 2) + $19 >> 2], 44) + $32 | 0;
      $9 = HEAP32[$2 + 4 >> 2];
      $0 = Math_imul($9, 12) + $8_1 | 0;
      $14 = HEAPF32[$0 + 8 >> 2];
      $17 = HEAPF32[$0 >> 2];
      $10_1 = Math_fround(Math_fround(HEAPF32[$1_1 + 16 >> 2] * $17) + HEAPF32[$1_1 + 32 >> 2]);
      $7_1 = Math_fround(Math_fround(Math_fround(HEAPF32[$1_1 + 8 >> 2] * $14) + Math_fround($10_1 + $10_1)) * $14);
      $28 = HEAPF32[$0 + 4 >> 2];
      $10_1 = Math_fround(Math_fround(HEAPF32[$1_1 + 20 >> 2] * $14) + HEAPF32[$1_1 + 28 >> 2]);
      $13 = Math_fround(Math_fround(Math_fround(HEAPF32[$1_1 + 4 >> 2] * $28) + Math_fround($10_1 + $10_1)) * $28);
      $10_1 = Math_fround(Math_fround(HEAPF32[$1_1 + 12 >> 2] * $28) + HEAPF32[$1_1 + 24 >> 2]);
      $10_1 = Math_fround(Math_abs(Math_fround($7_1 + Math_fround($13 + Math_fround(Math_fround(Math_fround(Math_fround(HEAPF32[$1_1 >> 2] * $17) + Math_fround($10_1 + $10_1)) * $17) + HEAPF32[$1_1 + 36 >> 2])))));
      $11_1 = HEAPF32[$1_1 + 40 >> 2];
      $11_1 = $11_1 == Math_fround(0.0) ? Math_fround(0.0) : Math_fround(Math_fround(1.0) / $11_1);
      $43 = HEAP32[$2 + 8 >> 2];
      if ($43) {
       $1_1 = Math_imul(HEAP32[($9 << 2) + $19 >> 2], 44) + $32 | 0;
       $21 = HEAPF32[$1_1 + 40 >> 2];
       $7_1 = $21 == Math_fround(0.0) ? Math_fround(0.0) : Math_fround(Math_fround(1.0) / $21);
       $0 = Math_imul($12_1, 12) + $8_1 | 0;
       $21 = HEAPF32[$0 + 8 >> 2];
       $26 = HEAPF32[$0 >> 2];
       $22 = Math_fround(Math_fround(HEAPF32[$1_1 + 16 >> 2] * $26) + HEAPF32[$1_1 + 32 >> 2]);
       $13 = Math_fround(Math_fround(Math_fround(HEAPF32[$1_1 + 8 >> 2] * $21) + Math_fround($22 + $22)) * $21);
       $22 = HEAPF32[$0 + 4 >> 2];
       $21 = Math_fround(Math_fround(HEAPF32[$1_1 + 20 >> 2] * $21) + HEAPF32[$1_1 + 28 >> 2]);
       $14 = Math_fround(Math_fround(Math_fround(HEAPF32[$1_1 + 4 >> 2] * $22) + Math_fround($21 + $21)) * $22);
       $21 = Math_fround(Math_fround(HEAPF32[$1_1 + 12 >> 2] * $22) + HEAPF32[$1_1 + 24 >> 2]);
       $27 = Math_fround($7_1 * Math_fround(Math_abs(Math_fround($13 + Math_fround($14 + Math_fround(Math_fround(Math_fround(Math_fround(HEAPF32[$1_1 >> 2] * $26) + Math_fround($21 + $21)) * $26) + HEAPF32[$1_1 + 36 >> 2]))))));
      } else {
       $27 = Math_fround(3402823466385288598117041.0e14)
      }
      $22 = Math_fround($11_1 * $10_1);
      $1_1 = $22 > $27;
      HEAPF32[$2 + 8 >> 2] = $1_1 ? $27 : $22;
      $1_1 = ($43 | 0) != 0 & $1_1;
      HEAP32[$2 + 4 >> 2] = $1_1 ? $12_1 : $9;
      HEAP32[$2 >> 2] = $1_1 ? $9 : $12_1;
      $41 = $41 + 1 | 0;
      if (($25 | 0) != ($41 | 0)) {
       continue
      }
      break;
     };
     $10($15 + 256 | 0, 0, 10240);
     $1_1 = $24;
     $0 = $25;
     while (1) {
      $4 = HEAP32[$1_1 >> 2] >>> 19 & 4095;
      $4 = ($15 + 256 | 0) + (($4 >>> 0 >= 2559 ? 2559 : $4) << 2) | 0;
      HEAP32[$4 >> 2] = HEAP32[$4 >> 2] + 1;
      $1_1 = $1_1 + 12 | 0;
      $0 = $0 - 1 | 0;
      if ($0) {
       continue
      }
      break;
     };
     $1_1 = 0;
     $0 = 0;
     while (1) {
      $4 = $1_1 + ($15 + 256 | 0) | 0;
      $3 = HEAP32[$4 >> 2];
      HEAP32[$4 >> 2] = $0;
      $0 = $0 + $3 | 0;
      $1_1 = $1_1 + 4 | 0;
      if (($1_1 | 0) != 10240) {
       continue
      }
      break;
     };
     $1_1 = 0;
     $0 = $24;
     while (1) {
      $4 = HEAP32[$0 >> 2] >>> 19 & 4095;
      $4 = ($15 + 256 | 0) + (($4 >>> 0 >= 2559 ? 2559 : $4) << 2) | 0;
      $2 = $4;
      $4 = HEAP32[$4 >> 2];
      HEAP32[$2 >> 2] = $4 + 1;
      HEAP32[($4 << 2) + $69 >> 2] = $1_1;
      $0 = $0 + 12 | 0;
      $1_1 = $1_1 + 1 | 0;
      if (($1_1 | 0) != ($25 | 0)) {
       continue
      }
      break;
     };
     $4 = $23 - $53 | 0;
     $82 = ($4 >>> 0) / 3 | 0;
     if ($18) {
      $1_1 = 0;
      $0 = $35;
      while (1) {
       HEAP32[$0 >> 2] = $1_1;
       $0 = $0 + 4 | 0;
       $1_1 = $1_1 + 1 | 0;
       if (($1_1 | 0) != ($18 | 0)) {
        continue
       }
       break;
      };
     }
     $74 = 0;
     $83 = $10($73, 0, $18);
     $89 = ($4 >>> 0) / 18 | 0;
     $70 = $82 >>> 1 | 0;
     $45 = 0;
     $51 = 0;
     while (1) { if(--clock.n<0&&clock.up()) yield;
      block86 : {
       $41 = Math_imul(HEAP32[($51 << 2) + $69 >> 2], 12) + $61 | 0;
       $10_1 = HEAPF32[$41 + 8 >> 2];
       if ($42 < $10_1) {
        break block86
       }
       if ($45 >>> 0 >= $82 >>> 0) {
        break block86
       }
       if ($25 >>> 0 > $70 >>> 0) {
        $7_1 = Math_fround(HEAPF32[(Math_imul(HEAP32[($70 << 2) + $69 >> 2], 12) + $61 | 0) + 8 >> 2] * Math_fround(1.5))
       } else {
        $7_1 = Math_fround(3402823466385288598117041.0e14)
       }
       block88 : {
        if (!($7_1 < $10_1)) {
         break block88
        }
        if (!($10_1 > $20)) {
         break block88
        }
        if ($45 >>> 0 > $89 >>> 0) {
         break block86
        }
       }
       $31 = HEAP32[$41 + 4 >> 2];
       $84 = $31 << 2;
       $44 = $84 + $19 | 0;
       $3 = HEAP32[$44 >> 2];
       $85 = $3 + $83 | 0;
       $16 = HEAP32[$41 >> 2];
       $71 = $16 << 2;
       $1_1 = HEAP32[$71 + $19 >> 2];
       $86 = $1_1 + $83 | 0;
       block89 : {
        if (HEAPU8[$85 | 0] | HEAPU8[$86 | 0]) {
         break block89
        }
        $87 = HEAPU8[$16 + $29 | 0];
        block90 : {
         $0 = ($1_1 << 2) + $68 | 0;
         $4 = HEAP32[$0 + 4 >> 2];
         $0 = HEAP32[$0 >> 2];
         if (($4 | 0) == ($0 | 0)) {
          break block90
         }
         $12_1 = $4 - $0 | 0;
         $6 = Math_imul($3, 12) + $8_1 | 0;
         $2 = Math_imul($1_1, 12) + $8_1 | 0;
         $1_1 = ($0 << 3) + $88 | 0;
         $0 = 0;
         $43 = 1;
         while (1) {
          block92 : {
           $4 = HEAP32[(HEAP32[$1_1 >> 2] << 2) + $35 >> 2];
           block91 : {
            if (($3 | 0) == ($4 | 0)) {
             break block91
            }
            $9 = HEAP32[(HEAP32[$1_1 + 4 >> 2] << 2) + $35 >> 2];
            if (($3 | 0) == ($9 | 0)) {
             break block91
            }
            if (($4 | 0) == ($9 | 0)) {
             break block91
            }
            $9 = Math_imul($9, 12) + $8_1 | 0;
            $4 = Math_imul($4, 12) + $8_1 | 0;
            $14 = HEAPF32[$4 >> 2];
            $10_1 = Math_fround(HEAPF32[$9 >> 2] - $14);
            $17 = HEAPF32[$4 + 4 >> 2];
            $26 = Math_fround(HEAPF32[$2 + 4 >> 2] - $17);
            $22 = Math_fround(HEAPF32[$2 >> 2] - $14);
            $11_1 = Math_fround(HEAPF32[$9 + 4 >> 2] - $17);
            $28 = Math_fround(Math_fround($10_1 * $26) - Math_fround($22 * $11_1));
            $27 = Math_fround(HEAPF32[$6 + 4 >> 2] - $17);
            $36 = Math_fround(HEAPF32[$6 >> 2] - $14);
            $17 = Math_fround(Math_fround($10_1 * $27) - Math_fround($36 * $11_1));
            $21 = HEAPF32[$4 + 8 >> 2];
            $34 = Math_fround(HEAPF32[$2 + 8 >> 2] - $21);
            $14 = Math_fround(HEAPF32[$9 + 8 >> 2] - $21);
            $26 = Math_fround(Math_fround($11_1 * $34) - Math_fround($26 * $14));
            $38 = Math_fround(HEAPF32[$6 + 8 >> 2] - $21);
            $11_1 = Math_fround(Math_fround($11_1 * $38) - Math_fround($27 * $14));
            $21 = Math_fround(Math_fround($14 * $22) - Math_fround($34 * $10_1));
            $10_1 = Math_fround(Math_fround($14 * $36) - Math_fround($38 * $10_1));
            if (Math_fround(Math_fround($28 * $17) + Math_fround(Math_fround($26 * $11_1) + Math_fround($21 * $10_1))) <= Math_fround(Math_fround(Math_sqrt(Math_fround(Math_fround(Math_fround($28 * $28) + Math_fround(Math_fround($26 * $26) + Math_fround($21 * $21))) * Math_fround(Math_fround($17 * $17) + Math_fround(Math_fround($11_1 * $11_1) + Math_fround($10_1 * $10_1)))))) * Math_fround(.25))) {
             break block92
            }
           }
           $1_1 = $1_1 + 8 | 0;
           $0 = $0 + 1 | 0;
           $43 = $12_1 >>> 0 > $0 >>> 0;
           if (($0 | 0) != ($12_1 | 0)) {
            continue
           }
          }
          break;
         };
         if (!($43 & 1)) {
          break block90
         }
         $70 = $70 + 1 | 0;
         break block89;
        }
        block99 : {
         block95 : {
          switch ($87 - 2 | 0) {
          case 1:
           $1_1 = $16;
           while (1) {
            $4 = HEAP32[$44 >> 2];
            $0 = $1_1 << 2;
            $1_1 = HEAP32[$0 + $37 >> 2];
            block97 : {
             if (($1_1 | 0) != -1) {
              if (($4 | 0) == HEAP32[($1_1 << 2) + $19 >> 2]) {
               break block97
              }
             }
             $1_1 = HEAP32[$0 + $40 >> 2];
             if (($1_1 | 0) != -1) {
              if (($4 | 0) == HEAP32[($1_1 << 2) + $19 >> 2]) {
               break block97
              }
             }
             $1_1 = $31;
            }
            HEAP32[$0 + $35 >> 2] = $1_1;
            $1_1 = HEAP32[$0 + $39 >> 2];
            if (($16 | 0) != ($1_1 | 0)) {
             continue
            }
            break;
           };
           break block99;
          case 0:
           $16 = HEAP32[$39 + $71 >> 2];
           $1_1 = HEAP32[($16 << 2) + (($31 | 0) == HEAP32[$37 + $71 >> 2] ? $40 : $37) >> 2];
           if (($1_1 | 0) == -1) {
            $1_1 = HEAP32[$39 + $84 >> 2]
           }
           HEAP32[$35 + $71 >> 2] = $31;
           $31 = $1_1;
           break;
          default:
           break block95;
          };
         }
         HEAP32[($16 << 2) + $35 >> 2] = $31;
        }
        HEAP8[$86 | 0] = 1;
        HEAP8[$85 | 0] = 1;
        $10_1 = HEAPF32[$41 + 8 >> 2];
        $20 = $10_1 > $20 ? $10_1 : $20;
        $74 = $74 + 1 | 0;
        $45 = $45 + (($87 | 0) == 1 ? 1 : 2) | 0;
       }
       $51 = $51 + 1 | 0;
       if (($25 | 0) != ($51 | 0)) {
        continue
       }
      }
      break;
     };
     if (!$74) {
      break block61
     }
     if ($18) {
      $2 = 0;
      while (1) {
       $1_1 = $2 << 2;
       $4 = HEAP32[$1_1 + $35 >> 2];
       if (($4 | 0) != ($2 | 0)) {
        $16 = HEAP32[($4 << 2) + $19 >> 2];
        if (($2 | 0) == HEAP32[$1_1 + $19 >> 2]) {
         $1_1 = Math_imul($16, 44) + $32 | 0;
         $0 = Math_imul($2, 44) + $32 | 0;
         HEAPF32[$1_1 >> 2] = HEAPF32[$0 >> 2] + HEAPF32[$1_1 >> 2];
         HEAPF32[$1_1 + 4 >> 2] = HEAPF32[$0 + 4 >> 2] + HEAPF32[$1_1 + 4 >> 2];
         HEAPF32[$1_1 + 8 >> 2] = HEAPF32[$0 + 8 >> 2] + HEAPF32[$1_1 + 8 >> 2];
         HEAPF32[$1_1 + 12 >> 2] = HEAPF32[$0 + 12 >> 2] + HEAPF32[$1_1 + 12 >> 2];
         HEAPF32[$1_1 + 16 >> 2] = HEAPF32[$0 + 16 >> 2] + HEAPF32[$1_1 + 16 >> 2];
         HEAPF32[$1_1 + 20 >> 2] = HEAPF32[$0 + 20 >> 2] + HEAPF32[$1_1 + 20 >> 2];
         HEAPF32[$1_1 + 24 >> 2] = HEAPF32[$0 + 24 >> 2] + HEAPF32[$1_1 + 24 >> 2];
         HEAPF32[$1_1 + 28 >> 2] = HEAPF32[$0 + 28 >> 2] + HEAPF32[$1_1 + 28 >> 2];
         HEAPF32[$1_1 + 32 >> 2] = HEAPF32[$0 + 32 >> 2] + HEAPF32[$1_1 + 32 >> 2];
         HEAPF32[$1_1 + 36 >> 2] = HEAPF32[$0 + 36 >> 2] + HEAPF32[$1_1 + 36 >> 2];
         HEAPF32[$1_1 + 40 >> 2] = HEAPF32[$0 + 40 >> 2] + HEAPF32[$1_1 + 40 >> 2];
        }
       }
       $2 = $2 + 1 | 0;
       if (($18 | 0) != ($2 | 0)) {
        continue
       }
       break;
      };
      $0 = 0;
      $1_1 = $37;
      while (1) {
       $4 = HEAP32[$1_1 >> 2];
       if (($4 | 0) != -1) {
        $3 = $4 << 2;
        $4 = HEAP32[$3 + $35 >> 2];
        block105 : {
         if (($4 | 0) != ($0 | 0)) {
          break block105
         }
         $4 = -1;
         $3 = HEAP32[$3 + $37 >> 2];
         if (($3 | 0) == -1) {
          break block105
         }
         $4 = HEAP32[($3 << 2) + $35 >> 2];
        }
        HEAP32[$1_1 >> 2] = $4;
       }
       $1_1 = $1_1 + 4 | 0;
       $0 = $0 + 1 | 0;
       if (($0 | 0) != ($18 | 0)) {
        continue
       }
       break;
      };
      $0 = 0;
      $1_1 = $40;
      while (1) {
       $4 = HEAP32[$1_1 >> 2];
       if (($4 | 0) != -1) {
        $3 = $4 << 2;
        $4 = HEAP32[$3 + $35 >> 2];
        block107 : {
         if (($4 | 0) != ($0 | 0)) {
          break block107
         }
         $4 = -1;
         $3 = HEAP32[$3 + $40 >> 2];
         if (($3 | 0) == -1) {
          break block107
         }
         $4 = HEAP32[($3 << 2) + $35 >> 2];
        }
        HEAP32[$1_1 >> 2] = $4;
       }
       $1_1 = $1_1 + 4 | 0;
       $0 = $0 + 1 | 0;
       if (($0 | 0) != ($18 | 0)) {
        continue
       }
       break;
      };
     }
     $13 = $20;
     $0 = 0;
     $1_1 = $33;
     $4 = 0;
     while (1) {
      $9 = HEAP32[(HEAP32[$1_1 >> 2] << 2) + $35 >> 2];
      $3 = HEAP32[($9 << 2) + $19 >> 2];
      $6 = HEAP32[(HEAP32[$1_1 + 4 >> 2] << 2) + $35 >> 2];
      $12_1 = HEAP32[($6 << 2) + $19 >> 2];
      block108 : {
       if (($3 | 0) == ($12_1 | 0)) {
        break block108
       }
       $16 = HEAP32[(HEAP32[$1_1 + 8 >> 2] << 2) + $35 >> 2];
       $2 = HEAP32[($16 << 2) + $19 >> 2];
       if (($2 | 0) == ($3 | 0)) {
        break block108
       }
       if (($2 | 0) == ($12_1 | 0)) {
        break block108
       }
       $3 = ($0 << 2) + $33 | 0;
       HEAP32[$3 >> 2] = $9;
       HEAP32[$3 + 8 >> 2] = $16;
       HEAP32[$3 + 4 >> 2] = $6;
       $0 = $0 + 3 | 0;
      }
      $1_1 = $1_1 + 12 | 0;
      $4 = $4 + 3 | 0;
      if ($23 >>> 0 > $4 >>> 0) {
       continue
      }
      break;
     };
     block110 : {
      if (!$72) {
       $23 = $0;
       break block110;
      }
      if ($0 >>> 0 <= $53 >>> 0) {
       $23 = $0;
       break block110;
      }
      if (!($13 >= $30)) {
       $23 = $0;
       break block110;
      }
      $30 = Math_fround(3402823466385288598117041.0e14);
      $23 = 0;
      $1_1 = $33;
      $4 = 0;
      while (1) {
       $3 = HEAP32[$1_1 >> 2];
       $10_1 = HEAPF32[(HEAP32[($3 << 2) + $47 >> 2] << 2) + $5 >> 2];
       if ($10_1 > $13) {
        $6 = $1_1 + 4 | 0;
        $9 = HEAP32[$6 >> 2];
        $6 = HEAP32[$6 + 4 >> 2];
        $12_1 = ($23 << 2) + $33 | 0;
        HEAP32[$12_1 >> 2] = $3;
        $12_1 = $12_1 + 4 | 0;
        HEAP32[$12_1 >> 2] = $9;
        HEAP32[$12_1 + 4 >> 2] = $6;
        $30 = $10_1 < $30 ? $10_1 : $30;
        $23 = $23 + 3 | 0;
       }
       $1_1 = $1_1 + 12 | 0;
       $4 = $4 + 3 | 0;
       if ($0 >>> 0 > $4 >>> 0) {
        continue
       }
       break;
      };
     }
     if ($23 >>> 0 > $53 >>> 0) {
      continue
     }
     break;
    };
    break block61;
   }
   (yield* $1($15 + 148 | 0, $33, $23, $18, $19));
  }
  block115 : {
   if ($23 >>> 0 <= $53 >>> 0) {
    $2 = $23;
    break block115;
   }
   if (!$72) {
    $2 = $23;
    break block115;
   }
   if (!($30 <= $42)) {
    $2 = $23;
    break block115;
   }
   $12_1 = 1;
   while (1) { if(--clock.n<0&&clock.up()) yield;
    $10_1 = Math_fround($30 * Math_fround(1.5));
    $14 = $10_1 < $42 ? $10_1 : $42;
    $10_1 = Math_fround(0.0);
    if ($81) {
     $1_1 = $5;
     $0 = $81;
     while (1) {
      $11_1 = HEAPF32[$1_1 >> 2];
      $10_1 = $10_1 < $11_1 ? ($11_1 <= $14 ? $11_1 : $10_1) : $10_1;
      $1_1 = $1_1 + 4 | 0;
      $0 = $0 - 1 | 0;
      if ($0) {
       continue
      }
      break;
     };
    }
    $30 = Math_fround(3402823466385288598117041.0e14);
    $2 = 0;
    $1_1 = $33;
    $0 = 0;
    while (1) {
     $4 = HEAP32[$1_1 >> 2];
     $11_1 = HEAPF32[(HEAP32[($4 << 2) + $47 >> 2] << 2) + $5 >> 2];
     if ($11_1 > $14) {
      $6 = $1_1 + 4 | 0;
      $9 = HEAP32[$6 >> 2];
      $6 = HEAP32[$6 + 4 >> 2];
      $3 = ($2 << 2) + $33 | 0;
      HEAP32[$3 >> 2] = $4;
      $4 = $3 + 4 | 0;
      HEAP32[$4 >> 2] = $9;
      HEAP32[$4 + 4 >> 2] = $6;
      $30 = $11_1 < $30 ? $11_1 : $30;
      $2 = $2 + 3 | 0;
     }
     $1_1 = $1_1 + 12 | 0;
     $0 = $0 + 3 | 0;
     if ($23 >>> 0 > $0 >>> 0) {
      continue
     }
     break;
    };
    if (!((($2 | 0) != ($23 | 0) | $12_1) & 1)) {
     $2 = $23;
     break block115;
    }
    $20 = $10_1 > $20 ? $10_1 : $20;
    if ($2 >>> 0 <= $53 >>> 0) {
     break block115
    }
    $12_1 = 0;
    $23 = $2;
    if ($30 <= $42) {
     continue
    }
    break;
   };
  }
  if ($55 & 536870912) {
   $43 = $10($73, 0, $18);
   if ($2) {
    $1_1 = $33;
    $0 = $2;
    while (1) {
     $4 = HEAP32[$1_1 >> 2];
     HEAP8[$4 + $43 | 0] = 1;
     HEAP8[HEAP32[($4 << 2) + $19 >> 2] + $43 | 0] = 1;
     $1_1 = $1_1 + 4 | 0;
     $0 = $0 - 1 | 0;
     if ($0) {
      continue
     }
     break;
    };
   }
   (yield* $1($15 + 148 | 0, $33, $2, $18, $19));
   if ($18) {
    $3 = 0;
    $44 = HEAP32[$15 + 152 >> 2];
    while (1) { if(--clock.n<0&&clock.up()) yield;
     block124 : {
      if (!HEAPU8[$3 + $43 | 0]) {
       break block124
      }
      $1_1 = HEAPU8[$3 + $29 | 0];
      if (1 << $1_1 & 22 ? $1_1 >>> 0 <= 4 : 0) {
       break block124
      }
      $9 = $3 << 2;
      $1_1 = HEAP32[$9 + $19 >> 2];
      if (($1_1 | 0) != ($3 | 0)) {
       $1_1 = Math_imul($1_1, 12) + $8_1 | 0;
       $23 = HEAP32[$1_1 >> 2];
       $4 = HEAP32[$1_1 + 4 >> 2];
       $0 = Math_imul($3, 12) + $8_1 | 0;
       HEAP32[$0 >> 2] = $23;
       HEAP32[$0 + 4 >> 2] = $4;
       HEAP32[$0 + 8 >> 2] = HEAP32[$1_1 + 8 >> 2];
       break block124;
      }
      $12_1 = Math_imul($3, 44) + $32 | 0;
      $60 = HEAPF32[$12_1 + 40 >> 2];
      $10_1 = Math_fround($60 * Math_fround(9.999999747378752e-05));
      $64 = HEAPF32[$12_1 + 32 >> 2];
      $16 = Math_imul($3, 12) + $8_1 | 0;
      $49 = HEAPF32[$16 + 8 >> 2];
      $34 = Math_fround($64 - Math_fround($10_1 * $49));
      $54 = Math_fround(0.0);
      $65 = HEAPF32[$12_1 + 16 >> 2];
      $22 = Math_fround($65 + Math_fround(0.0));
      $75 = HEAPF32[$12_1 >> 2];
      $21 = Math_fround($75 + $10_1);
      $14 = Math_fround($22 / $21);
      $76 = HEAPF32[$12_1 + 24 >> 2];
      $46 = HEAPF32[$16 >> 2];
      $26 = Math_fround($76 - Math_fround($46 * $10_1));
      $13 = Math_fround(Math_fround($14 * $26) - $34);
      $77 = HEAPF32[$12_1 + 20 >> 2];
      $78 = HEAPF32[$12_1 + 12 >> 2];
      $27 = Math_fround($78 + Math_fround(0.0));
      $11_1 = Math_fround($27 / $21);
      $34 = Math_fround(Math_fround($77 + Math_fround(0.0)) - Math_fround($22 * $11_1));
      $7_1 = HEAPF32[$12_1 + 4 >> 2];
      $28 = Math_fround(Math_fround($7_1 + $10_1) - Math_fround($27 * $11_1));
      $17 = Math_fround($34 / $28);
      $79 = HEAPF32[$12_1 + 28 >> 2];
      $50 = HEAPF32[$16 + 4 >> 2];
      $36 = Math_fround(Math_fround($11_1 * $26) - Math_fround($79 - Math_fround($10_1 * $50)));
      $38 = Math_fround($13 - Math_fround($17 * $36));
      $27 = Math_fround(Math_fround(0.0) - Math_fround($11_1 * Math_fround(0.0)));
      $13 = Math_fround(Math_fround(Math_fround(0.0) - Math_fround($14 * Math_fround(0.0))) - Math_fround($27 * $17));
      $63 = HEAPF32[$12_1 + 8 >> 2];
      $22 = Math_fround(Math_fround(Math_fround($63 + $10_1) - Math_fround($22 * $14)) - Math_fround($34 * $17));
      $30 = Math_fround($13 / $22);
      $34 = Math_fround(-$30);
      $66 = Math_fround($27 / $28);
      $67 = Math_fround(-$66);
      $10_1 = Math_fround(Math_fround($60 + $10_1) * Math_fround(9.999999974752427e-07));
      $57 = Math_fround(Math_fround(0.0) / $21);
      $27 = Math_fround(Math_fround(Math_fround(Math_fround(0.0) - Math_fround($57 * Math_fround(0.0))) - Math_fround($27 * $66)) - Math_fround($13 * $30));
      if ($10_1 < Math_fround(Math_abs($27))) {
       $54 = Math_fround(Math_fround(Math_fround($34 * $38) + Math_fround(Math_fround($67 * $36) + Math_fround(Math_fround($57 * $26) + Math_fround(-0.0)))) / $27)
      }
      if (!($10_1 < Math_fround(Math_abs($21)))) {
       break block124
      }
      if (!($10_1 < Math_fround(Math_abs($28)))) {
       break block124
      }
      if (!($10_1 < Math_fround(Math_abs($22)))) {
       break block124
      }
      $22 = Math_fround(Math_fround($34 * $54) + Math_fround($38 / $22));
      $13 = Math_fround(Math_fround($67 * $54) + Math_fround(Math_fround(Math_fround(-$17) * $22) + Math_fround($36 / $28)));
      $42 = Math_fround(Math_fround(Math_fround(-$57) * $54) + Math_fround(Math_fround(Math_fround(-$14) * $22) + Math_fround(Math_fround(Math_fround(-$11_1) * $13) + Math_fround(Math_fround(-$26) / $21))));
      $1_1 = $9 + $68 | 0;
      $0 = HEAP32[$1_1 + 4 >> 2];
      $1_1 = HEAP32[$1_1 >> 2];
      $6 = $0 - $1_1 | 0;
      $9 = ($1_1 << 3) + $44 | 0;
      $10_1 = Math_fround(0.0);
      $41 = ($0 | 0) == ($1_1 | 0);
      if (!$41) {
       $1_1 = $9;
       $4 = $6;
       while (1) {
        $0 = Math_imul(HEAP32[$1_1 + 4 >> 2], 12) + $8_1 | 0;
        $11_1 = Math_fround(HEAPF32[$0 + 8 >> 2] - $49);
        $14 = Math_fround($11_1 * $11_1);
        $11_1 = Math_fround(HEAPF32[$0 >> 2] - $46);
        $17 = Math_fround($11_1 * $11_1);
        $11_1 = Math_fround(HEAPF32[$0 + 4 >> 2] - $50);
        $11_1 = Math_fround($14 + Math_fround($17 + Math_fround($11_1 * $11_1)));
        $0 = Math_imul(HEAP32[$1_1 >> 2], 12) + $8_1 | 0;
        $14 = Math_fround(HEAPF32[$0 + 8 >> 2] - $49);
        $17 = Math_fround($14 * $14);
        $14 = Math_fround(HEAPF32[$0 >> 2] - $46);
        $21 = Math_fround($14 * $14);
        $14 = Math_fround(HEAPF32[$0 + 4 >> 2] - $50);
        $14 = Math_fround($17 + Math_fround($21 + Math_fround($14 * $14)));
        $10_1 = $10_1 < $14 ? $14 : $10_1;
        $10_1 = $10_1 < $11_1 ? $11_1 : $10_1;
        $1_1 = $1_1 + 8 | 0;
        $4 = $4 - 1 | 0;
        if ($4) {
         continue
        }
        break;
       };
      }
      $11_1 = Math_fround($22 - $49);
      $14 = Math_fround($11_1 * $11_1);
      $11_1 = Math_fround($42 - $46);
      $17 = Math_fround($11_1 * $11_1);
      $11_1 = Math_fround($13 - $50);
      $10_1 = Math_fround(Math_sqrt($10_1));
      if (Math_fround($14 + Math_fround($17 + Math_fround($11_1 * $11_1))) > Math_fround($10_1 * $10_1)) {
       break block124
      }
      $54 = HEAPF32[$12_1 + 36 >> 2];
      if (!$41) {
       $4 = 0;
       $12_1 = 1;
       while (1) {
        $1_1 = Math_imul(HEAP32[$9 + 4 >> 2], 12) + $8_1 | 0;
        $0 = Math_imul(HEAP32[$9 >> 2], 12) + $8_1 | 0;
        $14 = HEAPF32[$0 >> 2];
        $10_1 = Math_fround(HEAPF32[$1_1 >> 2] - $14);
        $17 = HEAPF32[$0 + 4 >> 2];
        $26 = Math_fround($50 - $17);
        $27 = Math_fround($46 - $14);
        $11_1 = Math_fround(HEAPF32[$1_1 + 4 >> 2] - $17);
        $28 = Math_fround(Math_fround($10_1 * $26) - Math_fround($27 * $11_1));
        $30 = Math_fround($13 - $17);
        $36 = Math_fround($42 - $14);
        $17 = Math_fround(Math_fround($10_1 * $30) - Math_fround($36 * $11_1));
        $21 = HEAPF32[$0 + 8 >> 2];
        $34 = Math_fround($49 - $21);
        $14 = Math_fround(HEAPF32[$1_1 + 8 >> 2] - $21);
        $26 = Math_fround(Math_fround($11_1 * $34) - Math_fround($26 * $14));
        $38 = Math_fround($22 - $21);
        $11_1 = Math_fround(Math_fround($11_1 * $38) - Math_fround($30 * $14));
        $21 = Math_fround(Math_fround($14 * $27) - Math_fround($34 * $10_1));
        $10_1 = Math_fround(Math_fround($14 * $36) - Math_fround($38 * $10_1));
        if (!(Math_fround(Math_fround($28 * $17) + Math_fround(Math_fround($26 * $11_1) + Math_fround($21 * $10_1))) <= Math_fround(Math_fround(Math_sqrt(Math_fround(Math_fround(Math_fround($28 * $28) + Math_fround(Math_fround($26 * $26) + Math_fround($21 * $21))) * Math_fround(Math_fround($17 * $17) + Math_fround(Math_fround($11_1 * $11_1) + Math_fround($10_1 * $10_1)))))) * Math_fround(.25)))) {
         $9 = $9 + 8 | 0;
         $4 = $4 + 1 | 0;
         $12_1 = $6 >>> 0 > $4 >>> 0;
         if (($4 | 0) != ($6 | 0)) {
          continue
         }
        }
        break;
       };
       if ($12_1 & 1) {
        break block124
       }
      }
      $10_1 = $60 == Math_fround(0.0) ? Math_fround(0.0) : Math_fround(Math_fround(1.0) / $60);
      $11_1 = Math_fround(Math_fround($65 * $42) + $64);
      $14 = Math_fround(Math_fround(Math_fround($63 * $22) + Math_fround($11_1 + $11_1)) * $22);
      $11_1 = Math_fround(Math_fround($77 * $22) + $79);
      $17 = Math_fround(Math_fround(Math_fround($7_1 * $13) + Math_fround($11_1 + $11_1)) * $13);
      $11_1 = Math_fround(Math_fround($78 * $13) + $76);
      $14 = Math_fround($10_1 * Math_fround(Math_abs(Math_fround($14 + Math_fround($17 + Math_fround(Math_fround(Math_fround(Math_fround($75 * $42) + Math_fround($11_1 + $11_1)) * $42) + $54))))));
      $11_1 = Math_fround(Math_fround($65 * $46) + $64);
      $17 = Math_fround(Math_fround(Math_fround($63 * $49) + Math_fround($11_1 + $11_1)) * $49);
      $11_1 = Math_fround(Math_fround($77 * $49) + $79);
      $7_1 = Math_fround(Math_fround(Math_fround($7_1 * $50) + Math_fround($11_1 + $11_1)) * $50);
      $11_1 = Math_fround(Math_fround($78 * $50) + $76);
      if ($14 > Math_fround(Math_fround(Math_fround($10_1 * Math_fround(Math_abs(Math_fround($17 + Math_fround($7_1 + Math_fround(Math_fround(Math_fround(Math_fround($75 * $46) + Math_fround($11_1 + $11_1)) * $46) + $54)))))) * Math_fround(1.5)) + Math_fround(9.999999974752427e-07))) {
       break block124
      }
      HEAPF32[$16 + 8 >> 2] = $22;
      HEAPF32[$16 + 4 >> 2] = $13;
      HEAPF32[$16 >> 2] = $42;
     }
     $3 = $3 + 1 | 0;
     if (($18 | 0) != ($3 | 0)) {
      continue
     }
     break;
    };
   }
   $7_1 = $59;
   $53 = $15 + 136 | 0;
   if ($18) {
    $0 = $52 >>> 2 | 0;
    $52 = 0;
    $23 = $48;
    while (1) {
     block776 : {
      if (!HEAPU8[$43 + $52 | 0]) {
       break block776
      }
      $1_1 = $48 ? HEAP32[$23 >> 2] : $52;
      if (HEAPU8[$29 + $52 | 0] == 4) {
       break block776
      }
      $1_1 = (Math_imul($0, $1_1) << 2) + $58 | 0;
      HEAPF32[$1_1 >> 2] = Math_fround(HEAPF32[$8_1 >> 2] * $7_1) + HEAPF32[$53 >> 2];
      HEAPF32[$1_1 + 4 >> 2] = Math_fround(HEAPF32[$8_1 + 4 >> 2] * $7_1) + HEAPF32[$53 + 4 >> 2];
      HEAPF32[$1_1 + 8 >> 2] = Math_fround(HEAPF32[$8_1 + 8 >> 2] * $7_1) + HEAPF32[$53 + 8 >> 2];
     }
     $23 = $23 + 4 | 0;
     $8_1 = $8_1 + 12 | 0;
     $52 = $52 + 1 | 0;
     if (($52 | 0) != ($18 | 0)) {
      continue
     }
     break;
    };
   }
  }
  block138 : {
   if (!($55 & 1073741824)) {
    break block138
   }
   if ($48) {
    break block138
   }
   if (!$2) {
    break block138
   }
   $3 = 0;
   $1_1 = $33;
   while (1) {
    $39 = $1_1 + 8 | 0;
    $0 = HEAP32[$39 >> 2];
    $19 = HEAP32[$1_1 >> 2];
    $8_1 = HEAPU8[$19 + $29 | 0] << 28;
    $9 = $1_1 + 4 | 0;
    $4 = HEAP32[$9 >> 2];
    $6 = $19 << 2;
    block140 : {
     if (($4 | 0) != HEAP32[$6 + $37 >> 2]) {
      $5 = 0;
      if (($19 | 0) != HEAP32[($4 << 2) + $40 >> 2]) {
       break block140
      }
     }
     $5 = -2147483648;
    }
    HEAP32[$1_1 >> 2] = $8_1 | $5 | $19;
    block142 : {
     if (HEAP32[($4 << 2) + $37 >> 2] != ($0 | 0)) {
      $5 = 0;
      if (($4 | 0) != HEAP32[($0 << 2) + $40 >> 2]) {
       break block142
      }
     }
     $5 = -2147483648;
    }
    HEAP32[$9 >> 2] = $4 | ($5 | HEAPU8[$4 + $29 | 0] << 28);
    block144 : {
     if (HEAP32[($0 << 2) + $37 >> 2] != ($19 | 0)) {
      $4 = 0;
      if (($0 | 0) != HEAP32[$6 + $40 >> 2]) {
       break block144
      }
     }
     $4 = -2147483648;
    }
    HEAP32[$39 >> 2] = $0 | ($4 | HEAPU8[$0 + $29 | 0] << 28);
    $1_1 = $1_1 + 12 | 0;
    $3 = $3 + 3 | 0;
    if ($2 >>> 0 > $3 >>> 0) {
     continue
    }
    break;
   };
  }
  block145 : {
   if (!$48) {
    break block145
   }
   if (!$2) {
    break block145
   }
   $1_1 = $2;
   while (1) {
    HEAP32[$33 >> 2] = HEAP32[(HEAP32[$33 >> 2] << 2) + $48 >> 2];
    $33 = $33 + 4 | 0;
    $1_1 = $1_1 - 1 | 0;
    if ($1_1) {
     continue
    }
    break;
   };
  }
  if ($80) {
   HEAPF32[$80 >> 2] = $62 * Math_fround(Math_sqrt($20))
  }
  $1_1 = HEAP32[$15 + 252 >> 2];
  $0 = ($15 + ($1_1 << 2) | 0) + 152 | 0;
  while (1) {
   if ($1_1) {
    FUNCTION_TABLE[HEAP32[291]](HEAP32[$0 >> 2]);
    $0 = $0 - 4 | 0;
    $1_1 = $1_1 - 1 | 0;
    continue;
   }
   break;
  };
  global$0 = $15 + 10496 | 0;
  return $2 | 0;
 }
 
 function $8($0) {
  $0 = $0 | 0;
  var $1_1 = 0, $2 = 0, $3 = 0;
  $2 = HEAP32[292];
  $0 = $2 + ($0 + 3 & -4) | 0;
  HEAP32[292] = $0;
  $3 = __wasm_memory_size() << 16;
  block1 : {
   if ($0 >>> 0 > $3 >>> 0) {
    $1_1 = -1;
    if ((__wasm_memory_grow(($0 - $3 | 0) + 65535 >>> 16 | 0) | 0) == -1) {
     break block1
    }
   }
   $1_1 = $2;
  }
  return $1_1 | 0;
 }
 
 function $10($0, $1_1, $2) {
  var $3 = 0, $4 = 0;
  block1 : {
   if ($0 & 3) {
    $3 = $0;
    break block1;
   }
   $4 = Math_imul($1_1 & 255, 16843009);
   block3 : {
    if ($2 >>> 0 < 16) {
     $3 = $0;
     break block3;
    }
    $3 = $0;
    while (1) {
     HEAP32[$3 + 12 >> 2] = $4;
     HEAP32[$3 + 8 >> 2] = $4;
     HEAP32[$3 + 4 >> 2] = $4;
     HEAP32[$3 >> 2] = $4;
     $3 = $3 + 16 | 0;
     $2 = $2 - 16 | 0;
     if ($2 >>> 0 > 15) {
      continue
     }
     break;
    };
   }
   if ($2 >>> 0 < 4) {
    break block1
   }
   while (1) {
    HEAP32[$3 >> 2] = $4;
    $3 = $3 + 4 | 0;
    $2 = $2 - 4 | 0;
    if ($2 >>> 0 > 3) {
     continue
    }
    break;
   };
  }
  if ($2) {
   while (1) {
    HEAP8[$3 | 0] = $1_1;
    $3 = $3 + 1 | 0;
    $2 = $2 - 1 | 0;
    if ($2) {
     continue
    }
    break;
   }
  }
  return $0;
 }
 
 function $11($0) {
  $0 = $0 | 0;
  var $1_1 = 0, $2 = 0, $3 = 0;
  $2 = HEAP32[292];
  $0 = $2 + ($0 + 7 & -8) | 0;
  HEAP32[292] = $0;
  $3 = __wasm_memory_size() << 16;
  block1 : {
   if ($0 >>> 0 > $3 >>> 0) {
    $1_1 = -1;
    if ((__wasm_memory_grow(($0 - $3 | 0) + 65535 >>> 16 | 0) | 0) == -1) {
     break block1
    }
   }
   $1_1 = $2;
  }
  return $1_1 | 0;
 }
 
 function $12($0) {
  $0 = $0 | 0;
  var $1_1 = 0;
  $1_1 = HEAP32[292];
  $0 = (($0 - $1_1 | 0) + 3 & -4) + $1_1 | 0;
  HEAP32[292] = $0;
  $1_1 = __wasm_memory_size() << 16;
  if ($0 >>> 0 > $1_1 >>> 0) {
   __wasm_memory_grow(($0 - $1_1 | 0) + 65535 >>> 16 | 0)
  }
 }
 
 bufferView = HEAPU8;
 initActiveSegments(imports);
 var FUNCTION_TABLE = [null, $11, $12];
 function __wasm_memory_size() {
  return buffer.byteLength >> 16;
 }
 
 function __wasm_memory_grow(pagesToAdd) {
  pagesToAdd = pagesToAdd | 0;
  var oldPages = __wasm_memory_size() | 0;
  var newPages = oldPages + pagesToAdd | 0;
  if ((oldPages <= newPages) && (newPages < 65536)) {
   if (oldPages < newPages) {
    var newBuffer = new ArrayBuffer(newPages << 16);
    var newHEAP8 = new Int8Array(newBuffer);
    newHEAP8.set(HEAP8);
    HEAP8 = new Int8Array(newBuffer);
    HEAP16 = new Int16Array(newBuffer);
    HEAP32 = new Int32Array(newBuffer);
    HEAPU8 = new Uint8Array(newBuffer);
    HEAPU16 = new Uint16Array(newBuffer);
    HEAPU32 = new Uint32Array(newBuffer);
    HEAPF32 = new Float32Array(newBuffer);
    HEAPF64 = new Float64Array(newBuffer);
    buffer = newBuffer;
    bufferView = HEAPU8;
   }
   return oldPages;
  }
  return -1;
 }
 
 return {
  "memory": Object.create(Object.prototype, {
   "grow": {
    "value": __wasm_memory_grow
   }, 
   "buffer": {
    "get": function () {
     return buffer;
    }
    
   }
  }), 
  "meshopt_simplify": $7, 
  "sbrk": $8
 };
}

const M=asmFunc({});

// a pause wherever the clock runs out. The error is an absolute one, borders are not locked, as in decode.js
export function* simplify(F,V,want,err){ if(M.memory.buffer.byteLength<1e6) M.memory.grow(480); const a=M.sbrk, n=F.length, te=a(4), ti=a(n*4), sp=a(V.length*4), si=a(n*4); new Float32Array(M.memory.buffer,sp,V.length).set(V); new Uint32Array(M.memory.buffer,si,n).set(F); yield; const k=yield* M.meshopt_simplify(ti,si,n,sp,V.length/3,12,want,Math.fround(err),4,te), o=new Uint32Array(M.memory.buffer,ti,k).slice(); a(te-a(0)); return o; }
