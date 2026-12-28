import * as c from '@tensorflow/tfjs-core';
import '@tensorflow/tfjs-backend-webgl';
import {loadGraphModel} from '@tensorflow/tfjs-converter';
window.TFL={setBackend:c.setBackend,ready:c.ready,tensor:c.tensor,fromPixels:c.browser.fromPixels,tidy:c.tidy,cast:c.cast,expandDims:c.expandDims,div:c.div,dispose:c.dispose,engine:c.engine,loadGraphModel,resizeBilinear:c.image.resizeBilinear,getBackend:c.getBackend};
