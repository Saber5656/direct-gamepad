import test from 'node:test';import assert from 'node:assert/strict';import {gates} from '../src/server.mjs';
test('gates: 全てyesでも無線接続済みにしない',()=>{const r=gates({linux:true,wifi:true,tsf:true,paired:true});assert.equal(r.backend,'NOT_CONNECTED');assert.equal(r.reportedMissing.length,0);});
test('gates: unknownは不足',()=>assert.equal(gates({linux:true}).reportedMissing.length,3));
