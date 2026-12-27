import React from 'react';
import {Composition} from 'remotion';
import {Shade} from './shade/Full';
export const Root: React.FC = () => <Composition id="Shade" component={Shade} width={1080} height={1920} fps={30} durationInFrames={1560} />;
